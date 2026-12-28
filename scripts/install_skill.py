#!/usr/bin/env python3
"""Install/update only this named global skill, with local per-machine config."""
import argparse, hashlib, json, os, shutil, subprocess, tempfile
from pathlib import Path

NAME = "personal-knowledge-management"

def digest_tree(directory):
    result = {}
    for p in sorted(directory.rglob("*")):
        if p.is_symlink():
            raise ValueError("Skill 包含符号链接，停止。")
        if p.is_file():
            result[p.relative_to(directory).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result

def atomic_json(path, value):
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")
    try:
        os.replace(temp, path)
    finally:
        if temp.exists(): temp.unlink()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--switch-root",action="store_true",help="明确允许将本机配置切换到当前个人知识库")
    a=parser.parse_args()
    root=Path(a.root).resolve()
    for p in ("README.md","AGENTS.md","INDEX.md","scripts/kb.py","08-Templates"):
        if not (root/p).exists(): raise ValueError("非个人知识库目录，停止。")
    git=subprocess.run(["git","-C",str(root),"rev-parse","--show-toplevel"],capture_output=True,text=True)
    if git.returncode or Path(git.stdout.strip()).resolve()!=root: raise ValueError("请先初始化独立的个人 Git 知识库。")
    source=root/"skills"/NAME
    if not (source/"SKILL.md").is_file(): raise ValueError("Skill 源文件缺失。")
    if source.is_symlink(): raise ValueError("拒绝读取符号链接源。")
    wanted=digest_tree(source)
    home=Path.home()
    dest=home/".agents"/"skills"/NAME
    cfg=home/".config"/NAME/"config.json"
    for p in (dest,cfg):
        if p.is_symlink(): raise ValueError("安装目标或配置为符号链接，不自动覆盖。")
    old={}
    if cfg.exists():
        old=json.loads(cfg.read_text(encoding="utf-8"))
        if not isinstance(old,dict): raise ValueError("现有配置格式异常。")
        if old.get("knowledge_root")!=str(root) and not a.switch_root:
            raise ValueError("本机已有其他知识库路径；确认切换时使用 --switch-root。")
    current=None
    if dest.exists():
        if not dest.is_dir(): raise ValueError("全局同名路径不是目录，停止。")
        current=digest_tree(dest)
        if current!=wanted and current!=old.get("installed_manifest"):
            raise ValueError("检测到未管理或本机已修改的同名 Skill；请先人工备份及合并，未覆盖。")
    cfg.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    dest.parent.mkdir(parents=True,exist_ok=True)
    # Stage new content on same filesystem and roll back on failure.
    backup=None
    staging=None
    changed=current!=wanted
    try:
        if changed:
            staging=Path(tempfile.mkdtemp(prefix=".pkm-stage-",dir=dest.parent))
            shutil.copytree(source,staging/"new")
            if digest_tree(staging/"new")!=wanted: raise ValueError("复制验证失败。")
            if dest.exists():
                backup=staging/"previous"
                dest.rename(backup)
            (staging/"new").rename(dest)
        atomic_json(cfg,{"knowledge_root":str(root),"installed_manifest":wanted,"schema":2})
    except BaseException:
        if changed and staging is not None:
            if backup is not None and backup.exists():
                if dest.exists(): shutil.rmtree(dest)
                backup.rename(dest)
            elif current is None and dest.exists(): shutil.rmtree(dest)
        raise
    finally:
        if staging is not None: shutil.rmtree(staging,ignore_errors=True)
    print("全局 Skill 已安装/更新" if changed else "全局 Skill 已是最新")
    print("Skill:",dest)
    print("个人知识库:",root)
    print("本机配置:",cfg)
    print("没有提交、推送或上传。")
if __name__=="__main__":
    try: main()
    except (ValueError,OSError,subprocess.SubprocessError) as e:
        raise SystemExit("安装停止："+str(e))

"""Run with python3 tests/smoke_test.py; tests a temporary copy, not your vault."""
import shutil
import subprocess
import tempfile
from pathlib import Path

source=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)/"vault"
    shutil.copytree(source,root,ignore=shutil.ignore_patterns(".git",".obsidian","__pycache__"))
    def run(*cmd, expected=0, contains=None):
        p=subprocess.run(cmd,cwd=root,capture_output=True,text=True)
        assert p.returncode==expected,(cmd,p.returncode,p.stdout,p.stderr)
        if contains is not None: assert contains in p.stdout,(cmd,p.stdout)
        print("PASS", " ".join(cmd))
        return p.stdout
    run("bash","init.sh",contains="初始化完成")
    run("bash","init.sh",contains="索引已是最新")
    run("python3","scripts/kb.py","search","Fragment",contains="Fragment生命周期检查.md")
    run("python3","scripts/kb.py","search","ANR",contains="ANR治理路线.md")
    run("python3","scripts/kb.py","classify","MVI UiState",contains="01-Android/Architecture/MVI")
    run("python3","scripts/kb.py","review",contains="检查完成")
    assert not run("git","remote").strip()
    x=root/"00-Inbox"/"临时测试.md"
    x.write_text("# 临时测试\n\n通用学习笔记。\n",encoding="utf-8")
    run("python3","scripts/kb.py","check",expected=1,contains="索引缺失或过期")
    run("python3","scripts/kb.py","index")
    run("python3","scripts/kb.py","check")
    y=x.with_name("临时测试副本.md")
    y.write_text(x.read_text(),encoding="utf-8")
    run("python3","scripts/kb.py","duplicates",contains="正文重复")
    y.unlink()
    x.write_text("# 临时测试\n\n[[不存在的条目]]\n",encoding="utf-8")
    run("python3","scripts/kb.py","check",expected=1,contains="断链/歧义 00-Inbox")
    secret="sk-"+"A"*30
    x.write_text("# 临时测试\n\n"+secret+"\n",encoding="utf-8")
    out=run("python3","scripts/kb.py","review",expected=1,contains="token-format")
    assert secret not in out
    x.unlink()
    run("python3","scripts/kb.py","index")
    run("python3","scripts/kb.py","check")
    print("Smoke tests passed.")

#!/usr/bin/env python3
"""Local-only knowledge base helpers; Python standard library."""
import argparse
import hashlib
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUCKETS = tuple(f"{n:02d}-" for n in range(10)) + ("99-",)
BLOCKED_SUFFIX = {".hprof", ".heapdump", ".log", ".trace", ".perfetto-trace", ".pem",
                  ".key", ".p12", ".jks", ".keystore", ".apk", ".aab", ".db", ".sqlite", ".sqlite3"}
TEXT_SUFFIX = {".md", ".txt", ".json", ".yaml", ".yml", ".xml", ".csv", ".kt", ".java", ".sh", ".py", ".toml", ".ini", ".properties", ".html"}
PATTERNS = {
    "private-key": re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    "credential-assignment": re.compile(r"""\b(?:api[_-]?key|access[_-]?token|secret[_-]?key|password|client[_-]?secret)\s*[:=]\s*["']?[A-Za-z0-9_./+=@!-]{12,}""", re.I),
    "bearer": re.compile(r"\bBearer\s+[A-Za-z0-9._~+/-]{20,}", re.I),
    "token-format": re.compile(r"\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b"),
    "internal-host": re.compile(r"\bhttps?://[^/\s<>]+\.(?:internal|local|corp|intranet)(?=[:/\s<>]|$)", re.I),
    "private-ip-url": re.compile(r"\bhttps?://(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})(?=[:/\s]|$)"),
    "personal-phone-candidate": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
}
def relative(p):
    return p.relative_to(ROOT).as_posix()

def all_files():
    # Skip only tool internals/cache; check ignored sensitive files elsewhere too.
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if any(x in {".git", ".obsidian", "__pycache__", ".trash"} for x in rel.parts):
            continue
        if p.is_symlink():
            yield p
        elif p.is_file() and not any(q.is_symlink() for q in p.parents if q != ROOT):
            yield p

def notes():
    return [p for p in all_files() if not p.is_symlink() and p.suffix == ".md" and p.relative_to(ROOT).parts[0].startswith(BUCKETS) and not relative(p).startswith("08-Templates/")]

def read(p):
    return p.read_text(encoding="utf-8")

def title(p):
    m = re.search(r"^# (.+)$", read(p), re.M)
    return m.group(1).strip() if m else p.stem

def git(*args):
    return subprocess.run(["git","-C",str(ROOT),*args], capture_output=True, text=True, check=False)

def search(query):
    tokens = query.casefold().split()
    rows=[]
    for p in notes():
        t=title(p).casefold()
        raw=read(p).casefold()
        if all(k in raw or k in relative(p).casefold() for k in tokens):
            score=sum((4 if k in t else 0)+(2 if k in relative(p).casefold() else 0)+min(raw.count(k),3) for k in tokens)
            rows.append((-score,relative(p)))
    for _, path in sorted(rows):
        print(path)
    if not rows: print("无字面匹配；请使用同义词、缩短关键词或人工判断。")
    return 0

def duplicate_groups():
    headings=defaultdict(list); hashes=defaultdict(list)
    for p in notes():
        headings[re.sub(r"\s+","",title(p)).casefold()].append(relative(p))
        raw=re.sub(r"\A---\n.*?\n---\n","",read(p),count=1,flags=re.S)
        norm=re.sub(r"\s+","",raw).casefold()
        hashes[hashlib.sha256(norm.encode()).hexdigest()].append(relative(p))
    return [(kind, values) for kind,groups in (("同标题",headings),("正文重复",hashes)) for values in groups.values() if len(values)>1]

def duplicates():
    groups=duplicate_groups()
    for kind, values in groups:
        print(kind+": "+" | ".join(values))
    print(f"重复候选组：{len(groups)}（语义相似需人工/AI检索）")
    return 0

def classify(query):
    rules={
        "01-Android/Performance/Memory": ["memory","内存","泄漏","hprof","gc root","leakcanary","heap"],
        "01-Android/Performance/ANR": ["anr","perfetto","线程等待","卡顿","锁竞争"],
        "01-Android/Architecture/MVI": ["mvi","reducer","uistate","单向数据流"],
        "01-Android/Architecture/MVVM": ["mvvm","viewmodel"],
        "01-Android/Coroutine": ["coroutine","协程","flow"],
        "01-Android/Compose": ["compose"],
        "01-Android/Gradle": ["gradle","构建"],
        "02-AI/AI-Coding": ["ai","codex","prompt","skill","agent","研发提效"],
        "03-Backend/SystemDesign": ["服务端","数据库","后端","系统设计"],
        "04-Industry/Logistics": ["物流","运输","tms","仓储"],
        "05-Management/TechnicalManagement": ["管理","团队","项目管理"],
        "07-Career/Achievements": ["成果","绩效","职业","简历"],
    }
    q=query.casefold()
    scores=sorted([(sum(1 for w in words if w in q),p) for p,words in rules.items()],reverse=True)
    for n,p in scores:
        if n: print(f"{n}  {p}")
    if not any(n for n,_ in scores): print("00-Inbox")
    print("仅建议；实战案例优先进入 06-CaseLibrary，成果进入 07-Career。")
    return 0

def index_content():
    out=["# 知识总索引","","由 scripts/kb.py index 生成。请勿手工编辑；知识条目修改后重新生成。"]
    groups=defaultdict(list)
    for p in notes():
        groups[p.relative_to(ROOT).parts[0]].append(p)
    for group, ps in sorted(groups.items()):
        out+=["","## "+group,""]
        for p in ps:
            path=relative(p)[:-3]
            out.append(f"- [[{path}]]")
    return "\n".join(out)+"\n"

def index():
    p=ROOT/"INDEX.md"
    if p.is_symlink(): print("拒绝写入符号链接 INDEX.md"); return 1
    desired=index_content()
    if p.exists() and read(p)==desired:
        print("索引已是最新")
    else:
        p.write_text(desired,encoding="utf-8")
        print("索引已更新")
    return 0

def scan():
    issues=0
    for p in all_files():
        loc=relative(p)
        if p.is_symlink():
            print(f"风险 {loc}: symbolic-link（不读取）"); issues+=1; continue
        if p.suffix.lower() in BLOCKED_SUFFIX or p.name==".env" or p.name.startswith(".env."):
            print(f"风险 {loc}: restricted-file-type"); issues+=1; continue
        if p.suffix.lower() not in TEXT_SUFFIX:
            continue
        # Scan supported text even if Git ignored it. Skip no oversized file silently.
        if p.stat().st_size>2_000_000:
            print(f"风险 {loc}: large-text-needs-review"); issues+=1; continue
        try:
            content=read(p)
        except (UnicodeError,OSError):
            print(f"风险 {loc}: unreadable-text"); issues+=1; continue
        for i,line in enumerate(content.splitlines(),1):
            for category,pattern in PATTERNS.items():
                if pattern.search(line):
                    print(f"风险 {loc}:{i}: {category}"); issues+=1
    print(f"敏感模式/文件风险：{issues}（不是合规认证）")
    return issues

def links():
    paths=set(); stems=defaultdict(list)
    for p in all_files():
        if not p.is_symlink() and p.suffix==".md":
            key=relative(p)[:-3]; paths.add(key); stems[p.stem].append(key)
    errors=0
    targets=[ROOT/"README.md",ROOT/"INDEX.md",*notes()]
    for p in targets:
        if not p.exists() or p.is_symlink(): continue
        raw=re.sub(r"```.*?```","",read(p),flags=re.S)
        for m in re.finditer(r"(?<!`)\[\[([^\]\n]+)\]\](?!`)",raw):
            target=m.group(1).split("|")[0].split("#")[0].removesuffix(".md").strip()
            if not target: continue
            valid=target in paths if "/" in target else len(stems[target])==1
            if not valid:
                print(f"断链/歧义 {relative(p)}:{raw.count(chr(10),0,m.start())+1}")
                errors+=1
    print(f"断链/歧义：{errors}")
    return errors

def check():
    issues=scan()+links()
    duplicates()
    idx=ROOT/"INDEX.md"
    if idx.is_symlink() or not idx.exists() or read(idx)!=index_content():
        print("索引缺失或过期，运行 index 并审阅差异。"); issues+=1
    print("检查完成；未覆盖图片、二进制及语义保密风险。")
    return 1 if issues else 0

def review():
    result=check()
    state=git("rev-parse","--show-toplevel")
    if state.returncode or Path(state.stdout.strip()).resolve()!=ROOT:
        print("未在独立 Git 根目录，请运行 init.sh")
        return 1
    # Avoid displaying raw diffs if a safety check failed.
    if result:
        print("存在阻断项，先人工处理，不继续展示 Git 差异。")
        return result
    for args in (("status","--short"),("diff","--stat"),("diff","--cached","--stat"),
                 ("diff","--check"),("diff","--cached","--check")):
        res=git(*args); print("git "+" ".join(args)); print(res.stdout.strip() or "(无输出)")
        if res.returncode:
            print("Git 检查失败"); result=1
    print("注意：需检查新文件内容、暂存区和历史；本命令没有提交或推送。")
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="cmd",required=True)
    for n in ("search","classify"):
        sub.add_parser(n).add_argument("query")
    for n in ("index","duplicates","check","review"):
        sub.add_parser(n)
    a=parser.parse_args()
    return {"search":lambda:search(a.query),"classify":lambda:classify(a.query),
            "index":index,"duplicates":duplicates,"check":check,"review":review}[a.cmd]()
if __name__=="__main__":
    try: sys.exit(main())
    except (OSError,UnicodeError) as e:
        print("本地文件读取/写入失败，请人工检查。",file=sys.stderr); sys.exit(1)

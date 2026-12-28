#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
cd "$ROOT"
test -f AGENTS.md && test -f scripts/kb.py || { echo "请从完整知识库运行"; exit 1; }
command -v git >/dev/null || { echo "请先安装 Git"; exit 1; }
command -v python3 >/dev/null || { echo "请先安装 Python 3.9+"; exit 1; }
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)' || { echo "需要 Python 3.9+"; exit 1; }
if [[ -e .git ]]; then
  [[ "$(git rev-parse --show-toplevel)" == "$ROOT" ]] || { echo "Git 根目录不一致"; exit 1; }
elif git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "此目录位于其他 Git 工程内。请移到个人独立目录。"; exit 1
else
  git init -q
fi
python3 scripts/kb.py index
python3 scripts/kb.py check
echo "初始化完成：$ROOT"
echo "打开 Obsidian Vault 与 Codex 项目；无自动提交、远程或上传。"

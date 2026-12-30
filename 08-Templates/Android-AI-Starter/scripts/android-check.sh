#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 || ! $1 =~ ^(:[a-zA-Z0-9_.-]+)+$ || ! $2 =~ ^[A-Z][a-zA-Z0-9_]*$ ]]; then
  echo "用法 bash scripts/android-check.sh :app Debug 或 :feature:reader DemoDebug" >&2
  exit 2
fi

module=$1
variant=$2
cd "$(dirname "$0")/.."
if [[ ! -x ./gradlew ]]; then
  echo "仓库根目录需要可执行的 Gradle Wrapper。" >&2
  exit 2
fi

exec ./gradlew "${module}:assemble${variant}" \
  "${module}:test${variant}UnitTest" \
  "${module}:lint${variant}"

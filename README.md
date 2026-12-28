# Personal Knowledge Base | 个人技术知识库

> 工作中学习，问题解决后沉淀，长期积累可复用的个人技术资产。

## 快速开始（macOS）

1. 下载 ZIP，在 Finder 解压；将整个 Personal-Knowledge-Base 文件夹移动至个人设备的 ~/Knowledge/ 下（也可选择其他个人目录）。若同名目录存在，不要覆盖。
2. 打开终端：
   ```bash
   cd "$HOME/Knowledge/Personal-Knowledge-Base"
   bash init.sh
   ```
   需要 Git 与 Python 3.9+；若缺少 Git，可按 macOS 提示安装 Command Line Tools（xcode-select --install）。Python 可通过 python.org 安装。初始化不联网、不安装软件、不自动提交、不配置远程、不上传。
3. 到 https://obsidian.md/ 安装 Obsidian，选择「打开本地文件夹作为仓库」，选择该根目录。打开本页。
4. Codex Desktop 中打开同一个本地文件夹作为独立项目；仓库内附带 .agents/skills/personal-knowledge-management/SKILL.md。可以直接请求使用 $personal-knowledge-management。如版本没有自动发现，请明确指示读取该 SKILL.md 和根目录 AGENTS.md。无需复制到公司项目或全局安装。
5. 进入 Obsidian 设置 → 核心插件 → 模板，启用并选定 08-Templates 文件夹；也可直接复制模板。模板中日期采用 Obsidian 内置变量，直接复制时请手填。

## 知识入口

- [[INDEX|知识总索引]]（运行 index 更新）
- [[00-Inbox/使用收件箱|临时收件箱]]
- [[01-Android/Performance/Memory/内存治理路线|Android 内存泄漏专题]]
- [[01-Android/Performance/ANR/ANR治理路线|ANR 专题]]
- [[01-Android/Architecture/MVI/MVVM到MVI渐进式演进|MVVM / MVI 专题]]
- [[02-AI/AI-Coding/AI辅助研发工作流|AI Coding 专题]]
- [[07-Career/LearningPlan/90天在职学习计划|90天在职学习计划]]
- [[08-Templates/技术案例模板]] · [[08-Templates/学习笔记模板]] · [[08-Templates/技术成果模板]]
- [[docs/日常维护指南]] · [[docs/数据安全与备份]]

## 日常命令（根目录执行）

| 命令 | 功能 |
|---|---|
| `python3 scripts/kb.py search "Fragment"` | 本地标题、标签、内容检索 |
| `python3 scripts/kb.py duplicates` | 完全重复、同标题候选 |
| `python3 scripts/kb.py classify "Fragment 内存泄漏"` | 关键词分类建议，不移动文件 |
| `python3 scripts/kb.py index` | 更新知识总索引（只改 INDEX.md） |
| `python3 scripts/kb.py check` | 检测断链、敏感模式、重复候选 |
| `python3 scripts/kb.py review` | 预审安全性、索引一致性及 Git 工作区，非零提示阻断项 |

## 使用 AI 的一句话

「使用 $personal-knowledge-management，将以下**已确认可个人留存的通用知识**沉淀到知识库：……。先检索去重、建议分类，再增量更新；检查安全、关联旧文档、更新索引并输出 Git Review。不要提交或推送。」

公司项目与个人知识库严格隔离；不得从工作仓库批量复制数据。详细限制见 AGENTS.md。

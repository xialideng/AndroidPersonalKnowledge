# Android 项目协作约定

从目录中挑与当前任务相关的资料。本文所有路径相对于仓库根目录。使用当前分支的构建脚本、代码、测试与已确认需求核对示例。发现冲突时，指出具体差异和对用户行为的影响。

- 查业务含义、导航和模块归属，读 [项目地图](docs/ai/project-map.md)。追踪到具体符号和调用方再改动。
- 写页面或组件，读 [Android 实现范例](docs/ai/android-patterns.md)。优先沿用当前模块的 UI 技术和已有实现，复用前核对生命周期与返回结果。
- 改动前看 [风险和验收](docs/ai/quality-gates.md) 中命中的行。提交范围以用户请求为准，保护已有修改。对外发送、提交与推送按用户授权执行。
- 修复缺陷先找到可区分修复前后的输入和预期。只有一行文案变化时，检查资源变体、格式参数和渲染即可。跨模块变更先列调用方和兼容性影响。
- 完成时给出实际命令、结果、未覆盖的场景和原因。区分代码审查、编译、自动化测试与设备行为。新增入口、公共契约或验证方式时同步相应文档。

按需使用以下流程。若工具没有列出对应技能，直接读取其文件即可。

| 任务 | 流程 |
| --- | --- |
| 实现新页面或交互 | [android-feature](.agents/skills/android-feature/SKILL.md) |
| 评审 Android 改动 | [android-review](.agents/skills/android-review/SKILL.md) |
| 调查对象持续保留 | [android-leak](.agents/skills/android-leak/SKILL.md) |

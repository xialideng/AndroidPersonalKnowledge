---
title: "AI 辅助研发工作流"
created: 2026-12-28
updated: 2026-12-30
status: reference
tags: [ai, codex, workflow]
---
# AI 辅助研发工作流

## 工作闭环
明确目标 → 给出获准范围的上下文 → AI 提出候选及证据缺口 → 人工确认 → 小步修改 → 测试与 Review → 沉淀通用知识。
用 AI 分析故障时，要求列出源码证据、可能原因、反例、可信度、验证步骤；对真实工作数据只使用公司授权工具和环境。

## 案例沉淀指令
使用 $personal-knowledge-management，将我提供的、已获准个人留存的通用原理整理为 Markdown；检索相似内容并优先更新。不得搜索公司工程或复制原始现场。不虚构测试与指标；更新索引并输出 Review。

## 如何评价
以减少重复排查、明确证据和验证质量衡量，不能仅看代码生成量。AI 结论必须审阅。

## 关联知识
- [[01-Android/Performance/Memory/内存治理路线]]
- [[01-Android/Performance/ANR/ANR治理路线]]
- [[02-AI/AI-Coding/Android AI工程配置模板|新项目接入、组件复用与质量门禁]]

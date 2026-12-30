---
title: "MVVM 状态管理检查"
created: 2026-12-28
updated: 2026-12-30
status: reference
tags: [android, mvvm, architecture]
---
# MVVM 状态管理检查

检查 ViewModel 职责、Repository 数据来源、Fragment 观察生命周期、多个状态是否存在不一致组合、重复请求和旧结果覆盖。MVVM 可以实现 UDF，并非 MVI 的反面。

优先统一关键业务状态为不可变 UiState，明确状态来源；保留简单页面现有结构。避免在 ViewModel 中持有 View、Activity 或 Fragment。为状态转移添加测试。

## 关联知识
- [[01-Android/Architecture/MVI/MVVM到MVI渐进式演进]]
- [[02-AI/AI-Coding/Android AI工程配置模板|MVVM 页面与公共组件模板]]

---
title: "MVVM 到 MVI 渐进式演进"
created: 2026-12-28
updated: 2026-12-28
status: reference
tags: [android, mvi, architecture, stateflow]
---
# MVVM 到 MVI 渐进式演进

## 学习路径
保留 ViewModel、Repository、UseCase；先挑选复杂表单/筛选页面而非全项目重构。
1. 统一 UiState，处理 Loading/Content/Error 的合法组合。
2. 将 UI 操作表达为 UiAction，明确状态更新入口和数据单向流动。
3. 对纯状态转移引入 reducer（不强制独立类）；网络、时间和文件等副作用在外部执行。
4. 明确取消、并发、去重、旧结果处理及进程重建。导航和提示按可靠性决定建模为持久状态及确认消费，或明确可丢失的瞬时 effect。
5. 单测记录 action、旧状态、新状态；增量上线并验证。

## MVI 流程
UI → UiAction → ViewModel/业务处理 → Reducer → UiState → UI。简单业务无需过度抽象。

## 参考
- https://developer.android.com/topic/architecture/ui-layer
- https://developer.android.com/topic/architecture/ui-layer/events

## 关联知识
- [[01-Android/Architecture/MVVM/MVVM状态管理检查]]
- [[01-Android/Architecture/MVI/轻量MVI示例]]

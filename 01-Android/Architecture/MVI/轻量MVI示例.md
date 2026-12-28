---
title: "轻量 MVI 示例"
created: 2026-12-28
updated: 2026-12-28
status: reference
tags: [android, mvi, stateflow]
---
# 轻量 MVI 示例

以下是原创、仅演示纯状态转移的 Kotlin 片段，未编译验证：
```kotlin
data class CounterState(val count: Int = 0)
sealed interface Action {
    data object Increment : Action
    data object Reset : Action
}
fun reduce(state: CounterState, action: Action): CounterState =
    when (action) {
        Action.Increment -> state.copy(count = state.count + 1)
        Action.Reset -> CounterState()
    }
```
ViewModel 使用 MutableStateFlow 保存状态，暴露 asStateFlow；dispatch 使用 update 调用 reduce。Fragment 在 viewLifecycleOwner.repeatOnLifecycle(STARTED) 中收集。业务异步流程需额外定义并发策略，不应在 update 的 lambda 中执行副作用。
单测：初始 0、递增 1、重置 0；再设计异步请求失败和旧结果被丢弃的测试。

## 关联知识
- [[01-Android/Architecture/MVI/MVVM到MVI渐进式演进]]

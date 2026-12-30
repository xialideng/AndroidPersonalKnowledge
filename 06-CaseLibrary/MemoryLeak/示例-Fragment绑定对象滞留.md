---
title: "示例：Fragment 绑定对象滞留"
created: 2026-12-28
updated: 2026-12-30
status: reference
tags: [case, memory, fragment]
---
# 示例：Fragment 绑定对象滞留

**教学构造案例，未实机验证，无公司代码或真实指标。**

假设 Fragment 返回栈保留实例，字段仍指向旧 binding。可能链：GC Root → 宿主相关对象 → FragmentManager → Fragment → binding → 旧 View。链是否真实必须以 Heap Dump 为准。

典型修复思路（Binding 为示例类型）：
```kotlin
private var binding: ScreenBinding? = null

override fun onDestroyView() {
    binding = null
    super.onDestroyView()
}
```
同时检查 Adapter、监听器及异步操作是否仍持有旧 View；不能仅清除字段便认定修复。

验证：使用自建页面反复导航和重建，记录 retained object 和引用链；验证重新进入仍能正确加载。状态：待实机验证。

## 关联知识
- [[01-Android/Performance/Memory/Fragment生命周期检查]]
- [[01-Android/Performance/Memory/GC Root与对象可达性]]
- [[01-Android/Performance/Memory/Android内存泄漏检测与修复验证|修复后的对照实验与验收记录]]

---
title: "Fragment 生命周期检查"
created: 2026-12-28
updated: 2026-12-30
status: reference
tags: [android, memory, fragment]
---
# Fragment 生命周期检查

Fragment 实例可能在 View 销毁后继续存活，实例字段不应长时间持有旧 View。典型排查点：ViewBinding、Adapter、View Listener、动画、回调、FragmentManager、协程收集作用域。

在 onDestroyView 清理 View 相关引用；使用 viewLifecycleOwner.lifecycleScope 和 repeatOnLifecycle 收集页面 UI 状态。需要跨 View 生命周期的任务留在合适 ViewModel，且不要捕获 View。对仍在执行的任务区分注销、取消和回调忽略；避免无条件改弱引用掩盖所有权问题。

验证：反复进入、退出、旋转、返回栈恢复，观察同类 retained object 是否持续出现；检查功能是否仍正常。

## 关联知识
- [[06-CaseLibrary/MemoryLeak/示例-Fragment绑定对象滞留]]
- [[01-Android/Performance/Memory/Android内存泄漏检测与修复验证|区分 Binding 与 Adapter 两条持有路径]]

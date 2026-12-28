---
title: "GC Root 与对象可达性"
created: 2026-12-28
updated: 2026-12-28
status: reference
tags: [android, memory, gc]
---
# GC Root 与对象可达性

从 GC Root 出发经强引用可达的对象通常不能被回收。两个无根对象互相引用并不必然泄漏；关键是是否存在超出预期生命周期的可达路径。例如长生命周期注册表持有监听器，而监听器捕获已销毁页面。

分析 Heap Dump 时看 shallow size（对象本身占用）与 retained size（若该对象被回收可一同释放的受支配对象内存估计），结合 dominator tree 与引用链。弱引用不等于万能修复；WeakHashMap 的强 value 若间接持有 key，仍可能阻止 key 回收。

实践：用自建示例对比注销监听器与未注销，观察泄漏报告；记录实际工具版本和结果。不要手动调用 GC 后就断言问题解决。

## 关联知识
- [[01-Android/Performance/Memory/内存治理路线]]

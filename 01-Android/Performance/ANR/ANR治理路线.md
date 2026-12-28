---
title: "ANR 治理路线"
created: 2026-12-28
updated: 2026-12-28
status: reference
tags: [android, anr, performance]
---
# ANR 治理路线

## 诊断步骤
1. 确认 ANR 类别、发生时段、系统版本与业务触发条件；不同组件超时规则不相同。
2. 对照 ANR trace 的主线程状态、完整堆栈与采集时间。等待状态需追踪锁持有者、同步调用或线程依赖。
3. Perfetto 查看调度、CPU、Binder 与阻塞区间；结合 APM、日志和 ApplicationExitInfo（适用版本）补证据。
4. 分类：主线程计算或 IO、锁竞争、Binder/系统服务、CPU 调度资源、第三方依赖、内存压力等。
5. 修复直接原因和根因，验证业务正确性与相同场景耗时。不盲目把全部工作切 IO。
## 常见误判
堆栈顶部可能只是现象，采样可能晚于 ANR；空闲堆栈不说明没有问题。没有等待依赖证据不判死锁。
## 参考
- https://developer.android.com/topic/performance/vitals/anr
- https://perfetto.dev/docs/

## 关联知识
- [[01-Android/Performance/ANR/ANR证据分析清单]]
- [[06-CaseLibrary/ANR/示例-主线程锁等待]]

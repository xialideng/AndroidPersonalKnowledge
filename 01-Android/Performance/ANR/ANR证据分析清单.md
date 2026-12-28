---
title: "ANR 证据分析清单"
created: 2026-12-28
updated: 2026-12-28
status: reference
tags: [android, anr, perfetto]
---
# ANR 证据分析清单

- [ ] 触发类型、时间相关性、受影响范围
- [ ] 主线程状态与完整堆栈，不只看栈顶
- [ ] 若等待锁，找到锁持有者和依赖链；若 Binder 调用，检查对端与系统调度
- [ ] Perfetto 中实际运行、Runnable、Blocked 状态区间以及 CPU 竞争
- [ ] 业务重现、线程池/协程并发上限、请求耗时
- [ ] 区分已证实事实、合理假设、证据缺口
- [ ] 修复后对照同场景性能、错误率与功能行为

## 关联知识
- [[01-Android/Performance/ANR/ANR治理路线]]

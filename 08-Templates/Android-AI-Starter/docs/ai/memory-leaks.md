# Android 对象保留排查手册

## 先判定哪一个对象应释放

以列表进入详情为例。若事务销毁了列表 View 并保留列表 Fragment 在返回栈，旧根 View 在 onDestroyView 后应可回收。Fragment 和它的 ViewModel 仍可能正常存活。若导航只执行 hide，先核对旧 View 是否确实销毁。旋转后要区分新旧实例。

1. 固定构建、设备、入口、等待条件和操作轮次。记录每次创建和销毁的实例标识，等待过渡动画、异步任务和预定缓存期限结束。
2. 在已有 LeakCanary 调试环境查看 retained object 和 leak trace。需要时用 Android Studio Memory Profiler 抓取同阶段堆快照，按类和实例检查强引用路径、支配关系与 retained size。确认堆分析工具的监控范围。
3. 沿 GC Root 走到应当释放的对象，找到持有者与目标生命周期分开的那条强引用。检查它何时建立、谁有责任解除，注意其他独立的保留路径。短时保留、堆高水位或单次告警只能作线索。
4. 在所有权结束处断开引用。按相同条件重跑，复查旧实例是否可回收、旧路径是否消失、存活实例是否随操作累积，并验证重新进入后功能正常。只看到告警消失时记录为「本轮未复现」。

## 常见路径与检查点

| 场景 | 优先检查 | 修复和复验 |
| --- | --- | --- |
| Activity 与单例 | 进程级缓存 → 旧 Activity 或带主题的 View | 旋转后查旧宿主。仅需进程上下文的服务用 applicationContext，界面对象按宿主解绑，复查主题与展示 |
| Fragment 旧 View | 返回栈 → Fragment → binding → 旧根 View | onDestroyView 清空成员，返回后使用新绑定 |
| RecyclerView | 长寿命 Adapter → 观察者 → 旧列表 | 跨 View 复用 Adapter 时解除旧关联，重建后仍能更新列表 |
| 监听器、广播、传感器 | 长寿命注册表 → callback → 旧页面 | 按注册范围成对注销，反复进出后一次事件只触发一次 |
| 协程与 Flow | 长寿命任务或收集器捕获 View | 使用 viewLifecycleOwner 和 repeatOnLifecycle，离页发送事件，返回确认只收集一次 |
| Handler、Runnable | MessageQueue → 延时消息 → 闭包 → 旧 View | 取消本页面自己的任务，越过原执行时间再复查，保留其他消息 |
| LiveData、Rx 订阅 | observeForever 或持续订阅捕获界面 | 优先绑定正确的 LifecycleOwner，显式观察按相同实例移除，按作用域释放订阅 |
| Dialog、PopupWindow | 缓存的窗口或回调持有旧宿主 | 按宿主释放，使用参数和结果传值，旋转、取消和关闭后检查旧宿主 |
| WebView | 父容器、桥接回调、静态缓存 | 按所有权移出容器、解除外部回调，永久弃用时 destroy，验证再进可用 |
| Compose | 外部注册或长寿命对象持有旧 lambda | 核对 DisposableEffect 的 key 与 onDispose，离开组合再进入检查注册数 |
| 动画与帧回调 | 循环动画、Choreographer 重投递持有 View | 停止循环与重投递，移除对应监听器，验证重新挂载后只启动一次 |
| 图片缓存和资源 | 缓存键增长、未释放的媒体资源、图片请求持有宿主 | 固定数据集和尺寸复查上限，按所有权取消请求或释放资源，对照托管堆与 Native 趋势 |

## 一个可证伪的练习

假设列表 Fragment 进入返回栈后，旧 View 被成员 binding 保留。先在详情页停留时检查旧 View 的引用链。如果链条经过 Adapter 的观察者，单清 binding 可能仍有其他路径。对照实际链选择修复点。例如页面持有可空成员且 Adapter 跨 View 复用时可写成下方形式。

```kotlin
override fun onDestroyView() {
    _binding?.list?.adapter = null
    _binding = null
    super.onDestroyView()
}
```

在详情页再次等待并检查旧实例，再返回列表操作一次。检查旧实例与列表更新能力两项。实际类名、调用顺序和所有权需在目标实现核对。

```text
目标与释放节点 / 复现条件 / 旧实例的关键强引用 / 假设与排除项 / 修改点 / 同条件复验 / 剩余风险
```

排查资料使用必要的引用关系摘要。原始堆快照可能含运行时个人数据，应留在获准的分析环境。

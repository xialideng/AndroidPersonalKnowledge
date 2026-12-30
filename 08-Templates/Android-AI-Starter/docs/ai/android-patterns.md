# Android 实现范例

下方以 Kotlin、Views 和 MVVM 为例。单模块可按功能分包。独立复用、构建隔离或团队归属明确时再拆 Gradle 模块。已有 Compose 页面可用同一状态模型，采用 collectAsStateWithLifecycle 和组合生命周期处理 UI 订阅。

## 一个页面从哪里开始

```text
feature/library/
  LibraryFragment.kt         渲染、点击、导航、弹窗结果
  LibraryViewModel.kt        加载、重试、请求并发
  LibraryState.kt            互斥的页面状态
data/books/
  BookRepository.kt          对 UI 提供书目，统一缓存和数据源
ui/common/                   经多个页面验证的纯展示组件
```

先选同技术栈、同交互复杂度的已验证页面作参考。在项目地图记录其路径和测试。以下片段演示一次性读取和重试。若详情修改后列表需要自动同步，可观察仓库的 Flow，或通过结果明确触发刷新，约定一个刷新来源。

```kotlin
data class Book(val id: String, val title: String)
interface BookRepository {
    suspend fun list(): List<Book>  // 主线程安全，读取失败抛 IOException
}

sealed interface LibraryState {
    object Loading : LibraryState
    object Empty : LibraryState
    object Failed : LibraryState
    data class Content(val books: List<Book>) : LibraryState
}

class LibraryViewModel(private val books: BookRepository) : ViewModel() {
    private val state = MutableStateFlow<LibraryState>(LibraryState.Loading)
    val uiState = state.asStateFlow()
    private var request: Job? = null

    init { load() }

    @MainThread
    fun load() {
        if (request?.isActive == true) return
        request = viewModelScope.launch {
            state.value = LibraryState.Loading
            state.value = try {
                val items = books.list()
                if (items.isEmpty()) LibraryState.Empty else LibraryState.Content(items)
            } catch (e: IOException) {
                LibraryState.Failed
            }
        }
    }
}
```

使用现有依赖注入或 ViewModel Factory 提供仓库。示例只处理契约中声明的读取失败。真实仓库按其错误模型映射，保留协程取消语义。页面用以下片段绑定状态，render 每次完整设置内容、空态、重试和进度的可见性。

```kotlin
// Fragment.onViewCreated 内，binding 属于本轮创建的 View
binding.retry.setOnClickListener { viewModel.load() }
viewLifecycleOwner.lifecycleScope.launch {
    viewLifecycleOwner.repeatOnLifecycle(Lifecycle.State.STARTED) {
        viewModel.uiState.collect { state -> render(state) }
    }
}
```

在 onDestroyView 中解除跨 View 生命周期复用的 Adapter 和监听器，清空成员 Binding。恢复所需的轻量 ID 可写入 SavedStateHandle，持久业务结果由仓库恢复。通过点击发起导航，避免状态重新收集时再次打开详情。

## 公共组件登记表

正式登记时补充实现与调用示例的相对路径。每个候选先查布局、类名和真实调用方，确认输入、返回及释放时机。下表是设计示例。

| 类型 | 适合复用的契约 | 归属及恢复 | 验收 |
| --- | --- | --- | --- |
| 状态 View | render(状态)、onRetry。文案和图标由调用方传入 | 由页面持有，刷新时覆盖旧展示 | 内容 → 空 → 错误 → 重试，旧内容与监听均正确 |
| 确认 DialogFragment | arguments 传 ID，Fragment Result 返回 ID 与选择 | 同一 FragmentManager 注册与发送，稳定 tag，展示前查重并防快速双击 | 弹窗旋转恢复、返回取消、确认只写一次 |
| 详情 Activity | 入口工厂封装 ID，Activity Result 契约返回变更结果 | 注册回调随宿主创建，校验缺失 ID，约定返回键和取消语义 | 入口缺参、进程重建、返回后只刷新一次 |

如果只有视觉样式相同，优先复用主题、样式或组合 View。只有宿主确实共享稳定的生命周期行为时才引入公共基类。

## 复用到下一个页面

复制下面这行作为组件记录。第二个调用方若需要业务开关，先尝试把业务决策放回调用方。

```text
名称 / 代码位置 / 适用与例外 / 输入 / 事件或结果 / 生命周期所有者 / 示例调用 / 回归用例
```

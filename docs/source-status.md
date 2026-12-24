# 来源状态

[返回首页](../README.md) · [English](source-status.en.md)

这是探针运行网络上的一次快照，不代表其他网络同样可达。样例检索、页面响应和数据接口是三种不同的检测，不可互相替代。

<!-- SOURCE_STATUS:START -->

最近一次实测 2026-12-24 23:10:12 UTC。状态来自运行探测的网络。

🟢 端点有响应 · 🔴 端点检测失败 · 🟡 未能确认。公告页有响应，不代表原服务可用。

| 来源 | 连通性 | 检测方式 | 实测状态 | 用途 |
| --- | --- | --- | --- | --- |
| [LibGen — .bz](https://libgen.bz/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 书目记录 |
| [LibGen — .vg](https://libgen.vg/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 书目记录 |
| [Z-Library](https://z-library.sk/) | 🔴 检测失败 | 页面响应 | 连接失败或上游错误 | 站内搜索，可能要求登录或验证 |
| [WeLib](https://welib.gl/) | 🟢 有响应 | 页面响应 | 页面可达 | 站内搜索，可能要求验证 |
| [My Anonamouse](https://www.myanonamouse.net/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 会员入口 |
| [Anna’s Archive](https://annas-archive.gl/) | 🟢 有响应 | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive — .pk](https://annas-archive.pk/) | 🟢 有响应 | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive — .gd](https://annas-archive.gd/) | 🟢 有响应 | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive Mirror Index](https://annas-archive.info/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 截图中的第三方监测目录 |
| [Open SLUM](https://open-slum.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 第三方镜像监测 |
| [Open SLUM 2.0](https://open-slum.pages.dev/) | 🟡 未确认 | 页面响应 | 响应无法识别 | 第三方镜像监测 |
| [Libmirror](https://libmirror.com/) | 🟢 有响应 | 页面响应 | 页面可达 | 第三方镜像监测 |
| [Libby](https://libbyapp.com/) | 🟢 有响应 | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |
| [BorrowBox](https://www.borrowbox.com/) | 🟢 有响应 | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |
| [Project Gutenberg](https://www.gutenberg.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（3 条） | 开放电子书 |
| [LibriVox](https://librivox.org/) | 🟢 有响应 | 样例检索（archive.org · LibriVox 馆藏） | 样例查询成功（8 条） | 有声书，兼用 Internet Archive 的 LibriVox 馆藏 |
| [Standard Ebooks](https://standardebooks.org/ebooks) | 🟢 有响应 | 样例检索 | 样例查询成功（1 条） | 开放电子书 |
| [Internet Archive](https://archive.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 数字馆藏与借阅 |
| [Open Library](https://openlibrary.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 书目、部分阅读与借阅 |
| [bence 做种观测](https://aa.bence.gay/) | 🟡 未确认 | 页面响应 | 跨域跳转 | 种子群观测与清单 |
| [bence 历史数据](https://aa.bence.gay/api/history?range=24h) | 🟢 有响应 | 数据接口 | 数据接口可用（96 个观测点） | 种子群历史统计 |
| [ATor](https://project-elyx.github.io/ATor/) | 🟢 有响应 | 页面响应 | 页面可达 | 按空间筛选种子及种子群观测 |
| [r/trackers](https://www.reddit.com/r/trackers/) | 🟢 有响应 | 页面响应 | 页面可达 | 社区讨论 |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | 🟢 有响应 | 页面响应 | 页面可达 | 社区讨论 |
| [r/Annas_Archive](https://www.reddit.com/r/Annas_Archive/) | 🟢 有响应 | 页面响应 | 页面可达 | 社区讨论 |

<!-- SOURCE_STATUS:END -->

**人工观察（历史反馈，非本次实测）**：2026-12-23 18:28（北京时间）有特定网络可登录 Z-Library 的人工反馈。登录后的服务功能未独立核验；上表圆圈仍只表示本次自动探针的检测结果。

可在本地应用中重新检测。维护者可运行 `python probe.py --refresh-readme` 同步更新中英文详情页和首页状态表。

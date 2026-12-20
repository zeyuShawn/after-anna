# 来源状态

[返回首页](../README.md) · [English](source-status.en.md)

这是探针运行网络上的一次快照，不代表其他网络同样可达。样例检索、页面响应和数据接口是三种不同的检测，不可互相替代。

<!-- SOURCE_STATUS:START -->

最近一次实测 2026-12-19 15:20:17 UTC。状态来自运行探测的网络。

| 来源 | 检测方式 | 实测状态 | 用途 |
| --- | --- | --- | --- |
| [LibGen — .bz](https://libgen.bz/) | 样例检索 | 样例查询成功（8 条） | 书目记录 |
| [LibGen — .vg](https://libgen.vg/) | 样例检索 | 样例查询成功（8 条） | 书目记录 |
| [Z-Library](https://z-library.sk/) | 页面响应 | 连接失败或上游错误 | 站内搜索，可能要求登录或验证 |
| [WeLib](https://welib.gl/) | 页面响应 | 页面可达 | 站内搜索，可能要求验证 |
| [My Anonamouse](https://www.myanonamouse.net/) | 页面响应 | 页面可达 | 会员入口 |
| [Anna’s Archive](https://annas-archive.gl/) | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive — .pk](https://annas-archive.pk/) | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive — .gd](https://annas-archive.gd/) | 页面响应 | 返回公告页 | 原服务域名 |
| [Anna’s Archive Mirror Index](https://annas-archive.info/) | 页面响应 | 页面可达 | 截图中的第三方监测目录 |
| [Open SLUM](https://open-slum.org/) | 页面响应 | 页面可达 | 第三方镜像监测 |
| [Open SLUM 2.0](https://open-slum.pages.dev/) | 页面响应 | 响应无法识别 | 第三方镜像监测 |
| [Libmirror](https://libmirror.com/) | 页面响应 | 页面可达 | 第三方镜像监测 |
| [Libby](https://libbyapp.com/) | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |
| [BorrowBox](https://www.borrowbox.com/) | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |
| [Project Gutenberg](https://www.gutenberg.org/) | 样例检索（gutendex.com） | 样例查询成功（3 条） | 开放电子书 |
| [LibriVox](https://librivox.org/) | 样例检索（archive.org · LibriVox 馆藏） | 样例查询成功（8 条） | 有声书，兼用 Internet Archive 的 LibriVox 馆藏 |
| [Standard Ebooks](https://standardebooks.org/ebooks) | 样例检索 | 样例查询成功（1 条） | 开放电子书 |
| [Internet Archive](https://archive.org/) | 样例检索 | 样例查询成功（8 条） | 数字馆藏与借阅 |
| [Open Library](https://openlibrary.org/) | 样例检索 | 样例查询成功（8 条） | 书目、部分阅读与借阅 |
| [bence 做种观测](https://aa.bence.gay/) | 页面响应 | 跨域跳转 | 种子群观测与清单 |
| [bence 历史数据](https://aa.bence.gay/api/history?range=24h) | 数据接口 | 数据接口可用（96 个观测点） | 种子群历史统计 |
| [ATor](https://project-elyx.github.io/ATor/) | 页面响应 | 页面可达 | 按空间筛选种子及种子群观测 |
| [r/trackers](https://www.reddit.com/r/trackers/) | 页面响应 | 页面可达 | 社区讨论 |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | 页面响应 | 页面可达 | 社区讨论 |

<!-- SOURCE_STATUS:END -->

可在本地应用中重新检测。维护者可运行 `python probe.py --refresh-readme` 同步更新中英文详情页和首页摘要。

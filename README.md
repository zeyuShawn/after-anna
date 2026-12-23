<h1 align="center">
  <img src="docs/assets/hero-zh.png" width="880" alt="Anna’s Rebirth · 安娜的档案保存与跨源查询">
</h1>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

Anna’s Rebirth 是一个数字档案保存与书目核对项目，帮助志愿者参与保存，也帮助读者从多个来源确认所查书籍的版次和馆藏。

## 快速入口

- **[参与数字档案保存](docs/anna-archive-seeding.md)**：查看保存指南，按可用硬盘空间选择任务，或提交需要核实的来源线索。
- **[查找书目并核对版次](#查询资料与镜像)**：在本地工具输入书名或 ISBN，对照多家馆藏的书目记录；也可以先看[《海国图志》版次示例](#版次示例海国图志)。

**每日监测：** 下方的 [来源状态监测](#来源状态监测)记录站点连通性、样例检索和数据接口的实测结果；[Reddit 热帖扫描](#reddit-热帖扫描)汇总三个社区的相关帖子与代表性评论。社区消息与实测结论分开记录。另设 [Save Anna 项目专区](#save-anna--档案保存进展)，展示该项目的看板快照。

## Reddit 热帖扫描

<!-- COMMUNITY_WATCH:START -->

### 2026-12-23 · 日更观察（北京时间）

| 社区 | 帖子与值得关注的评论 | 判读 |
| --- | --- | --- |
| [r/Annas_Archive](https://www.reddit.com/r/Annas_Archive/) | 热门、新帖公开索引滞后；可见讨论仍多为旧公告和后续交流，未检索到可核实的新服务公告。 | 检索不完整，未发现恢复证据。 |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | [既有讨论](https://www.reddit.com/r/Piracy/comments/1ypnt0s/bookpiracy_subreddit_has_been_quietly_banned/)仍有后续评论；未核实到能改变上期来源状态判断的新进展。 | 旧帖仍在更新，但评论不是实测。 |
| [r/trackers](https://www.reddit.com/r/trackers/) | 热门、新帖公开索引滞后，未检索到可核实的保存或馆藏状态新进展。 | 检索不完整，不代表没有新帖。 |

**延伸观察 · [r/technology 12 月 22 日热帖](https://www.reddit.com/r/technology/comments/1yqq3qf/meta_allegedly_seeded_82_tb_of_pirated_books_via/)**：围绕 Meta 的著作权诉讼再次引发讨论。[公开报道](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months)涉及 12 月 16 日起的原告动议，不是法院新的判决；[评论](https://www.reddit.com/r/technology/comments/1yqq3qf/comment/19uhmimly96ar/)也讨论了难以确认权利归属的馆藏。可访问性、权利状态与实际保存覆盖是不同问题，不能由诉讼报道推断原服务恢复。

<!-- COMMUNITY_WATCH:END -->

[社区观察与筛选口径](docs/community-watch.md)

## 来源状态监测

<!-- SOURCE_STATUS:START -->

最近一次实测 2026-12-22 23:11:05 UTC。状态来自运行探测的网络。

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

[检测口径](docs/source-status.md) · [架构与维护](docs/architecture.md)

## Save Anna · 档案保存进展

[![Save Anna 社区项目专题](docs/assets/save-anna.svg)](https://saveanna.org/)

Save Anna 是一个社区发起的档案保存看板，基于 ATor 汇总种群健康状况。这是独立社区项目，不是 Anna’s Rebirth 或 Anna’s Archive 的官方服务。

**[前往 Save Anna 看板 ↗](https://saveanna.org/)** · [ATor 工具](https://github.com/Project-ELYX/ATor)

**网站状态**　🟢 看板页面有响应 · 2026-12-21 16:30（北京时间）实测

**看板快照**　2026-12-21 16:10（北京时间） · [Save Anna 公开统计](https://saveanna.org/)

| 总计 | 死种 | 濒危 | 勉强 | 健康 |
| ---: | ---: | ---: | ---: | ---: |
| **25,386** | 6,343 | 2,789 | 10,024 | 6,230 |

这是 Save Anna 按其口径公布的种群数量，不是文件数，也不表示 Anna’s Archive 原站已恢复。此处不是实时数据，最新状态以项目看板为准。

## 版次示例：《海国图志》

> **目标版本：魏源《海国图志》 · 1852 年 · 百卷本**
>
> **馆藏书目**：[神户大学藏本记录](https://ci.nii.ac.jp/ncid/BC14741083)，用于核对出版年份和卷数。
>
> **现存扫描**：[国图藏百卷本影像索引（卷 1–100）](docs/haiguo-tuzhi-1852.md)，逐卷链接到维基共享资源的文件说明页。
>
> **在线转录**：[维基文库卷一百](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100)，是可查阅的正文，不当作同一刻本的影像。

**另一个版次：** [中央研究院著录的 1847 年六十卷本](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015)。同名不等于同版。

## 查询资料与镜像

输入**书名或 ISBN**，即可并排查看来源返回的逐条记录。ISBN 命中以来源明确返回的 ISBN 为依据。结果显示可读、可尝试借阅、有声版本或阅读待核。有些来源会在 ISBN 查询后按题名补查，返回的其他版本会单独标明。

用 Python 3.10 或更高版本，在仓库目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python probe.py
```

打开[本地查询界面](http://127.0.0.1:8765)。试搜 `The Federalist Papers`，再输入 `9780451528810` 核对 Signet 版。查询会使用运行电脑的网络。单个来源超时会单独标记，已返回的结果仍可查看。

## 贡献者与贡献

| 贡献者 | 已公开的贡献 |
| --- | --- |
| [@zeyuShawn](https://github.com/zeyuShawn) | 发起项目，提供中文做种教程线索。[发布做种资源索引](docs/anna-archive-seeding.md) · [建立贡献指南与提报模板](https://github.com/zeyuShawn/annas-rebirth/commit/523fcd94af7f23ea52895a619deb53208bb5735c) · [补充《海国图志》版次示例](https://github.com/zeyuShawn/annas-rebirth/commit/55c80896679a8431bb253bb470cc61f60fe3b224) · [实现跨源查询与站点检测](probe.py) |

中文做种视频由西洲制作，链接和核验说明见[教程索引](docs/anna-archive-seeding.md#中文教程)。

[社区提交的 Issues](https://github.com/zeyuShawn/annas-rebirth/issues) · [Pull Requests](https://github.com/zeyuShawn/annas-rebirth/pulls) · [GitHub 提交贡献者](https://github.com/zeyuShawn/annas-rebirth/graphs/contributors)

## 一起维护

发现了新的教程或可靠来源，可以提交[来源报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml)。发现同名作品、译本或版次被混淆，可以提交[版本匹配报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=match-report.yml)。想直接改文档或贡献代码，请看[贡献指南](CONTRIBUTING.md)。

## 许可证

项目代码采用 [MIT 许可证](LICENSE)。第三方来源的书目数据和内容适用各来源的许可。

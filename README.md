# Anna’s Rebirth

**让愿意帮忙的人找到参与方式，让找资料的人找到可核对的入口。**

Anna’s Rebirth 是围绕安娜的档案保存与恢复的社区项目。我们汇集做种教程和社区保存项目，也整理可查书目、公开文本和镜像状态的入口。

> [!TIP]
> **有闲置硬盘，想帮安娜的档案多留一份副本？**
>
> **[从做种入门与资源索引开始 →](docs/anna-archive-seeding.md)**
>
> 先按可用空间挑选合适的种子，再用 qBittorrent 确认任务是否开始做种。

[查询资料与镜像](#查询资料与镜像) · [来源与可用状态](#来源与可用状态) · [查看贡献者与贡献](#贡献者与贡献) · [提交贡献](CONTRIBUTING.md)

## 参与保存

```mermaid
flowchart TD
    Start["我想参与保存"] --> Disk["我有闲置硬盘"]
    Start --> Doc["我能核对资料"]
    Disk --> Pick["按可用空间筛选种子"]
    Pick --> Check["在客户端确认已开始做种"]
    Doc --> Share["补充教程或报告失效入口"]
    classDef entry fill:#193b37,stroke:#193b37,color:#ffffff
    classDef action fill:#e5f1eb,stroke:#538371,color:#163d34
    class Start entry
    class Check,Share action
```

| 我现在想做什么 | 从哪里开始 |
| --- | --- |
| 第一次做种，想按步骤操作 | [做种入门与资源索引](docs/anna-archive-seeding.md) |
| 看手头的硬盘能放下哪些任务 | [ATor 容量筛选](https://project-elyx.github.io/ATor/) |
| 看哪些集合缺少完整副本 | [种子群状态与历史观测](https://aa.bence.gay/) |
| 补充教程或报告失效入口 | [提交资料或来源报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml) |

## 查询资料与镜像

输入**书名或 ISBN**，即可并排查看来源返回的逐条记录。ISBN 命中以来源明确返回的 ISBN 为依据。结果显示可读、可尝试借阅、有声版本或阅读待核。有些来源会在 ISBN 查询后按题名补查，返回的其他版本会单独标明。

用 Python 3.10 或更高版本，在仓库目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python probe.py
```

打开[本地查询界面](http://127.0.0.1:8765)。试搜 `The Federalist Papers`，再输入 `9780451528810` 核对 Signet 版。查询会使用运行电脑的网络。单个来源超时会单独标记，已返回的结果仍可查看。

<details>
<summary>看一个版次核对示例：《海国图志》1852 年百卷本</summary>

| 查到的内容 | 核对来源 |
| --- | --- |
| 1852 年百卷本馆藏书目 | [神户大学藏本记录](https://ci.nii.ac.jp/ncid/BC14741083) |
| 同年刻本的一卷扫描 | [中国国家图书馆藏卷四十八](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf) |
| 1847 年六十卷本 | [中央研究院书目](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015) |
| 卷一百在线转录 | [维基文库正文](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100) |

</details>

## 来源与可用状态

下表涵盖原先提供的书库、借阅渠道和社区项目。「样例检索」会验证该来源能否返回逐条记录。「页面响应」只反映指定页面的可达性，站内检索或借阅权限需要另行核对。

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

在应用中点击「检查入口」可重新检测。维护者可运行 `python probe.py --refresh-readme` 更新这张表。截图里的 [Libby 原参考](https://en.wikipedia.org/wiki/Libby_(service))、[SLUM 原搜索入口](https://www.google.com/search?q=Shadow+Library+Uptime+Monitor+%28SLUM%29+open-slum) 与上表对应。截图另提到一个复活项目，公开名称和网址仍待核实。


## 贡献者与贡献

| 贡献者 | 已公开的贡献 |
| --- | --- |
| [@zeyuShawn](https://github.com/zeyuShawn) | 发起项目，提供中文做种教程线索。[发布做种资源索引](docs/anna-archive-seeding.md) · [建立贡献指南与提报模板](https://github.com/zeyuShawn/annas-rebirth/commit/523fcd94af7f23ea52895a619deb53208bb5735c) · [补充《海国图志》版次示例](https://github.com/zeyuShawn/annas-rebirth/commit/55c80896679a8431bb253bb470cc61f60fe3b224) · [实现跨源查询与站点检测](probe.py) |

中文做种视频由西洲制作，链接和核验说明见[教程索引](docs/anna-archive-seeding.md#中文教程)。

[社区提交的 Issues](https://github.com/zeyuShawn/annas-rebirth/issues) · [Pull Requests](https://github.com/zeyuShawn/annas-rebirth/pulls) · [GitHub 提交贡献者](https://github.com/zeyuShawn/annas-rebirth/graphs/contributors)

## 一起维护

发现了新的教程或可靠来源，可以提交[来源报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml)。发现同名作品、译本或版次被混淆，可以提交[版本匹配报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=match-report.yml)。想直接改文档或贡献代码，请看[贡献指南](CONTRIBUTING.md)。

## English

Anna’s Rebirth is a community project about preserving Anna’s Archive. It brings together seeding guides and preservation tools, plus a locally runnable cross-source title and ISBN search. [Start with the seeding guide](docs/anna-archive-seeding.md) · [Contribute](CONTRIBUTING.md)

项目代码采用 [MIT 许可证](LICENSE)。第三方来源的书目数据和内容适用各来源的许可。

# 安娜的档案做种入门与资源索引

**想给安娜的档案留一份备份？先看现有硬盘能装下哪个数据包，再用客户端确认自己是否在做种。**

安娜的档案团队在 2026 年 12 月 16 日报告失去服务器访问权限。此后社区继续跟踪种子群的保存状态。做种可以增加数据副本。要恢复一个可搜索的网站，还需要有可用的书目、检索服务和运维。 [事件报道](https://www.tomshardware.com/software/cloud-storage/worlds-largest-open-library-goes-offline-unexpectedly-servers-hit-by-mystery-enforcement-action-annas-archive-backed-up-by-volunteers-exploring-options-for-long-term-preservation) · [社区讨论](https://news.ycombinator.com/item?id=50924202)

资料核验日期为 2026 年 12 月 19 日。

## 按你现在遇到的问题找

| 你想知道什么 | 从这里开始 |
| --- | --- |
| 我只有几 GB 空间，还能做什么？ | 先在 ATor 按可用空间筛一遍。若这个容量下找不到合适的数据包，可以改做目录核对、教程补充或链接报错。 [ATor 容量筛选](https://project-elyx.github.io/ATor/) |
| 我第一次用 qBittorrent | 看安装和界面入门。从官网下载对应系统版本，想先熟悉流程可以用 Ubuntu 官方种子练习。 [qBittorrent 官方下载](https://www.qbittorrent.org/download) · [入门 Wiki](https://github.com/qbittorrent/qBittorrent/wiki/I-Am-New-To-QBittorrent) · [Ubuntu 官方种子](https://ubuntu.com/download/alternative-downloads#bittorrent) |
| 我已经有数据，想让客户端接着做种 | 把任务的保存位置对准已有文件，再执行「强制重新校验」。校验后看进度和状态，确认本机识别到了多少已有数据。 [qBittorrent 设置说明](https://github.com/qbittorrent/qBittorrent/wiki/Explanation-of-Options-in-qBittorrent) · [已有数据的操作讨论](https://www.reddit.com/r/qBittorrent/comments/18z95t4) |
| 我想知道哪些集合缺做种者 | bence 的页面适合看集合和历史趋势。ATor 适合按大小和观测状态筛选任务。 [bence 做种观测](https://aa.bence.gay/) · [ATor 使用说明](https://github.com/Project-ELYX/ATor#readme) |

## 中文教程

| 材料 | 内容与核验情况 |
| --- | --- |
| **视频《如何给安娜的档案种子文件做种》** | 小红书作者西洲，时长 1 分 51 秒。已核验笔记说明，并抽查视频里的磁力链接导入和 qBittorrent 任务列表。作者建议关注标红、完整做种者较少的条目。下载结束后可在客户端确认任务是否进入做种状态。 [小红书原链接](https://xhslink.com/o/5t9mnUjLVLR) |
| **图文《做种者想保护安娜档案，需要多大硬盘？》** | 根据用户提供的截图整理。作者用社区讨论说明，少量空间也可能找到能保存的小数据包，关键取决于当时的清单与实际任务大小。截图所引的 Reddit 原帖本次未读到正文，容量数字保留为经验线索。 [截图所引 Hacker News 讨论](https://news.ycombinator.com/item?id=40672215) |
| **图文《成为做种者》** | 根据用户提供的截图整理。可见部分覆盖 Windows 和 macOS 安装，以及 qBittorrent 的任务字段。查具体界面时可配合当前版本的官方说明。 [qBittorrent 官方下载](https://www.qbittorrent.org/download) · [qBittorrent Wiki](https://github.com/qbittorrent/qBittorrent/wiki) |

### 第一次操作时，先看这几个字段

| 字段 | 怎么理解 |
| --- | --- |
| **Size** | 先看客户端显示的任务数据量和实际选择的文件。小小的 `.torrent` 文件只用来描述任务，磁盘空间按实际数据计算。 |
| **Progress / Status** | 已有数据先核对保存路径和校验进度，再看任务是否进入做种状态。 |
| **Seeds / Peers** | Seeds 对应完整副本的参与者。Peers 是同一任务的其他参与者，列表数量取决于客户端看到的连接或 tracker 报告。 |
| **Upload** | 显示当前是否有人从你这里取数据。短时上传为零，也可能只是当下没有上传请求。 |

## 看状态和清单时，怎么判断信息是否有用

- **bence 做种观测**提供集合浏览与历史数据。公开历史接口可用于核对统计时间。当前核验覆盖页面与历史接口，清单的完整覆盖未逐项核验。 [观测页](https://aa.bence.gay/) · [近 24 小时历史](https://aa.bence.gay/api/history?range=24h)
- **ATor**提供按容量筛选和风险排序。它的分组阈值与 bence 有区别，比对时优先看实际做种数及数据时间。观测值为零表示当时没有观察到完整做种者，仍可能有部分数据分散在其他参与者手中。 [ATor](https://project-elyx.github.io/ATor/) · [ATor 社区讨论](https://news.ycombinator.com/item?id=50955002)
- **AnnasTorrentMirror**适合维护种子目录的人，提供清单导入、tracker 观测和历史查询。它的公开代码可作为目录格式与监测方法的参考。 [AnnasTorrentMirror 源码](https://github.com/BlueBlock/annas-torrent-mirror)

## 一起补充教程

补充资源时，提供原链接、语言和适用系统，并用一句话说明它解决的问题。能看到内容的，记录核验日期。需要登录的资源保留入口与核验状态。遇到失效链接、版本界面变化或容量数据过期，可以通过探针的来源报告提出。 [探针来源报告](https://github.com/zeyuShawn/archive-probe/issues/new?template=source-report.yml)

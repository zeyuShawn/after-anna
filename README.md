# Anna’s Rebirth

**让愿意帮忙的人找到参与方式，让找资料的人找到可核对的入口。**

Anna’s Rebirth 是围绕安娜的档案保存与恢复的社区项目。我们汇集做种教程和社区保存项目，也整理可查书目、公开文本和镜像状态的入口。

> [!TIP]
> **有闲置硬盘，想帮安娜的档案多留一份副本？**
>
> **[从做种入门与资源索引开始 →](docs/anna-archive-seeding.md)**
>
> 先按可用空间挑选合适的种子，再用 qBittorrent 确认任务是否开始做种。

[查询资料与镜像](#查询资料与镜像) · [查看贡献者与贡献](#贡献者与贡献) · [提交贡献](CONTRIBUTING.md)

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

| 想查什么 | 可用入口 | 能核对什么 |
| --- | --- | --- |
| 书目或指定 ISBN | [Open Library](https://openlibrary.org/) | 作者、版次与馆藏记录 |
| 可在线阅读的公版作品 | [Project Gutenberg](https://www.gutenberg.org/) | 可读文本及其格式 |
| 镜像入口状态 | [Open SLUM](https://open-slum.org/) | 第三方监测节点及各入口的观察结果 |

这些外部入口现在可用。项目内的跨源检索仍在规划，目标是把同一版本在不同来源的证据放在一起，并显示哪些镜像实际返回了结果。

<details>
<summary>看一个版次核对示例：《海国图志》1852 年百卷本</summary>

| 查到的内容 | 核对来源 |
| --- | --- |
| 1852 年百卷本馆藏书目 | [神户大学藏本记录](https://ci.nii.ac.jp/ncid/BC14741083) |
| 同年刻本的一卷扫描 | [中国国家图书馆藏卷四十八](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf) |
| 1847 年六十卷本 | [中央研究院书目](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015) |
| 卷一百在线转录 | [维基文库正文](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100) |

</details>

## 贡献者与贡献

| 贡献者 | 已公开的贡献 |
| --- | --- |
| [@zeyuShawn](https://github.com/zeyuShawn) | 发起项目，提供中文做种教程线索。[发布做种资源索引](docs/anna-archive-seeding.md) · [建立贡献指南与提报模板](https://github.com/zeyuShawn/annas-rebirth/commit/523fcd94af7f23ea52895a619deb53208bb5735c) · [补充《海国图志》版次示例](https://github.com/zeyuShawn/annas-rebirth/commit/55c80896679a8431bb253bb470cc61f60fe3b224) |

中文做种视频由西洲制作，链接和核验说明见[教程索引](docs/anna-archive-seeding.md#中文教程)。

[社区提交的 Issues](https://github.com/zeyuShawn/annas-rebirth/issues) · [Pull Requests](https://github.com/zeyuShawn/annas-rebirth/pulls) · [GitHub 提交贡献者](https://github.com/zeyuShawn/annas-rebirth/graphs/contributors)

## 一起维护

发现了新的教程或可靠来源，可以提交[来源报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml)。发现同名作品、译本或版次被混淆，可以提交[版本匹配报告](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=match-report.yml)。想直接改文档或贡献代码，请看[贡献指南](CONTRIBUTING.md)。

## English

Anna’s Rebirth is a community project about preserving Anna’s Archive. It brings together seeding guides, community preservation tools, and starting points for catalog and mirror lookup. [Start with the seeding guide](docs/anna-archive-seeding.md) · [Contribute](CONTRIBUTING.md)

项目代码采用 [MIT 许可证](LICENSE)。第三方来源的书目数据和内容适用各来源的许可。

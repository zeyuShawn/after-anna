# 探针 · Archive Probe

> [!TIP]
> **有闲置硬盘，想帮安娜的档案做种？**
>
> **[从《安娜的档案做种入门与资源索引》开始 →](docs/anna-archive-seeding.md)**
>
> 先按可用空间找合适的数据包，再用 qBittorrent 确认是否开始做种。

一次查询，看看分散在不同书库里的资料，哪些来源有你要的版本，哪些有可读的其他版本，哪些目前查不到结果。

**项目状态** · 社区共建，首版设计中。下面的样例来自已核验的来源记录，聚合界面和自动查询流程待实现。

## 一次查询会看到什么

要找魏源《海国图志》的咸丰二年（1852）百卷本，可以输入 `魏源 海国图志 1852 百卷本`。以下用公开记录演示如何区分版次和可用内容。

| 来源 | 已核验的证据 | 计划呈现 |
| --- | --- | --- |
| CiNii Books | 神户大学藏古微堂 1852 年百卷本 | 目标版本。有[馆藏书目](https://ci.nii.ac.jp/ncid/BC14741083) |
| 中国国家图书馆数字影像 | 1852 年刻本卷四十八的扫描件，收录于 Wikimedia Commons | 目标版本的部分卷册。[卷四十八影像](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf) |
| 中央研究院数字典藏 | 1847 年扬州刻本，六十卷 | 同一作品的其他版本。[六十卷本书目](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015) |
| 维基文库 | 可阅读卷一百的在线转录 | 同一作品的转录。[卷一百文本](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100) |

同一书库的多个镜像归为一个来源，每个入口的观测单独保留。探针显示查询时间和匹配依据，并区分已查询但未命中、查询失败与需要人工查询。

## 首版计划

- **检索** · 输入书名、作者或 ISBN。接通 LibGen、Open Library 与 Project Gutenberg。把同一版本的记录放到一起，另列同一作品的其他版本。
- **镜像状态** · 在探针运行的网络上验证入口是否还能返回书目结果。对验证页、关停公告和查询错误给出对应状态。
- **保存状态** · 接入 [Anna’s Archive 种子群观测](https://aa.bence.gay/)的历史统计，显示数据时间、健康分组与趋势。集合级观测保留在保存状态页。

## 一起维护

发现一个新目录，或者原有入口已经失效？请提交[来源报告](https://github.com/zeyuShawn/archive-probe/issues/new?template=source-report.yml)。发现译本或版次匹配错误？请提交[版本匹配报告](https://github.com/zeyuShawn/archive-probe/issues/new?template=match-report.yml)。想贡献检索适配器或改进文档，可以先读[贡献指南](CONTRIBUTING.md)。

## English overview

Archive Probe is a community-maintained project for finding the same work across independent catalogs and mirror sites. A search for the 1852 edition of Wei Yuan’s *Illustrated Treatise on the Maritime Kingdoms* illustrates what the results should show: a catalog record for the 100-volume edition, a scan of one volume, an earlier 60-volume edition, and an online transcription. The first release is in planning. It will show edition evidence, per-mirror search observations, and separate archive health statistics.

Report a [source or mirror](https://github.com/zeyuShawn/archive-probe/issues/new?template=source-report.yml), report an [edition match](https://github.com/zeyuShawn/archive-probe/issues/new?template=match-report.yml), or see [how to contribute](CONTRIBUTING.md).

## 许可证

项目代码采用 [MIT 许可证](LICENSE)。第三方来源的书目数据和内容适用各来源的许可。

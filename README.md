# 探针 · Archive Probe

一次查询，看看分散在不同书库里的资料，哪些来源有你要的版本，哪些有可读的其他版本，哪些目前查不到结果。

**项目状态** · 社区共建，首版设计中。下面的样例来自已核验的来源记录，聚合界面和自动查询流程待实现。

## 一次查询会看到什么

以 Jane Austen 的《傲慢与偏见》为例，输入 Penguin Classics 版 ISBN `9780141439518`。

| 来源 | 已核验的证据 | 计划呈现 |
| --- | --- | --- |
| Library Genesis | 搜索返回同 ISBN 的版本记录 | 同一版本。每个镜像域名单独显示查询结果和观测时间 |
| Open Library | ISBN 对应 Penguin Books 的书目记录 | 同一版本。有书目记录 |
| Project Gutenberg | 收录 Jane Austen 的同一作品 | 同一作品。公版可读 |

[出版方版本目录](https://www.penguin.co.uk/books/55905/pride-and-prejudice-by-austen-jane/9780141439518) · [Open Library ISBN 记录](https://openlibrary.org/isbn/9780141439518.json) · [Project Gutenberg 作品页](https://www.gutenberg.org/ebooks/1342)

同一书库的多个镜像归为一个来源，每个入口的观测单独保留。探针显示查询时间和匹配依据，并区分已查询但未命中、查询失败与需要人工查询。

## 首版计划

- **检索** · 输入书名、作者或 ISBN。接通 LibGen、Open Library 与 Project Gutenberg。把同一版本的记录放到一起，另列同一作品的其他版本。
- **镜像状态** · 在探针运行的网络上验证入口是否还能返回书目结果。对验证页、关停公告和查询错误给出对应状态。
- **保存状态** · 接入 [Anna’s Archive 种子群观测](https://aa.bence.gay/)的历史统计，显示数据时间、健康分组与趋势。集合级观测保留在保存状态页。

## 一起维护

发现一个新目录，或者原有入口已经失效？请提交[来源报告](https://github.com/zeyuShawn/archive-probe/issues/new?template=source-report.yml)。发现译本或版次匹配错误？请提交[版本匹配报告](https://github.com/zeyuShawn/archive-probe/issues/new?template=match-report.yml)。想贡献检索适配器或改进文档，可以先读[贡献指南](CONTRIBUTING.md)。

## English overview

Archive Probe is a community-maintained project for finding the same work across independent catalogs and mirror sites. For Jane Austen’s *Pride and Prejudice*, ISBN `9780141439518` identifies a specific edition in Library Genesis and Open Library, while Project Gutenberg has a readable public-domain version of the same work. The first release is in planning. It will show edition evidence, per-mirror search observations, and separate archive health statistics.

Report a [source or mirror](https://github.com/zeyuShawn/archive-probe/issues/new?template=source-report.yml), report an [edition match](https://github.com/zeyuShawn/archive-probe/issues/new?template=match-report.yml), or see [how to contribute](CONTRIBUTING.md).

## 许可证

项目代码采用 [MIT 许可证](LICENSE)。第三方来源的书目数据和内容适用各来源的许可。

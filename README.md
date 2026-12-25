<h1 align="center">
  <img src="docs/assets/hero-zh.svg" width="880" alt="after-anna · 全球开放知识库监测">
</h1>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

> **人永远有检索知识的需求。** 知识不应依赖任何一个平台的存续。

**after-anna** 是面向全球的开放知识库监测项目，持续关注公共图书馆、数字档案、开放获取论文、开放学术元数据和公共数据平台的可用状态、馆藏与服务变化。我们记录知识在哪里、如何合法获取、是否仍可检索，不托管第三方内容。

**[浏览知识库状态 ↓](#来源状态监测)** · **[最新动态 ↓](#全球知识库动态与社区观察)** · **[本地书目检索 ↓](#跨源书目检索)** · **[参与贡献](CONTRIBUTING.md)**

**独立阅读版：** [在线知识库监测站](https://zeyushawn.github.io/after-anna/) · [下载静态 HTML](docs/index.html)（下载后本地浏览器打开，完全不依赖 GitHub；来源站点仍须按各自网络和访问条件访问）。

## 来源状态监测

<!-- SOURCE_STATUS:START -->

最近一次实测 2026-12-25 15:10:24 UTC。状态来自运行探测的网络。

🟢 端点有响应 · 🔴 端点检测失败 · 🟡 未能确认。公告页有响应，不代表原服务可用。

| 来源 | 连通性 | 检测方式 | 实测状态 | 用途 |
| --- | --- | --- | --- | --- |
| [Project Gutenberg](https://www.gutenberg.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（3 条） | 公版与开放电子书 |
| [LibriVox](https://librivox.org/) | 🟢 有响应 | 样例检索（archive.org · LibriVox 馆藏） | 样例查询成功（8 条） | 公版有声书 |
| [Standard Ebooks](https://standardebooks.org/ebooks) | 🟢 有响应 | 样例检索 | 样例查询成功（1 条） | 公版电子书 |
| [Internet Archive](https://archive.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 数字馆藏与借阅 |
| [Open Library](https://openlibrary.org/) | 🟢 有响应 | 样例检索 | 样例查询成功（8 条） | 书目、部分阅读与借阅 |
| [Wikisource](https://wikisource.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 开放文本 |
| [Wikimedia Commons](https://commons.wikimedia.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 开放许可与公版数字资源 |
| [HathiTrust](https://www.hathitrust.org/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 数字馆藏，访问按权限 |
| [Library of Congress](https://www.loc.gov/collections/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 公共馆藏及数字档案 |
| [Digital Public Library of America](https://dp.la/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 公共馆藏联合发现 |
| [Europeana](https://www.europeana.eu/en) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 公共馆藏联合发现 |
| [Gallica / BnF](https://gallica.bnf.fr/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 公共馆藏及数字档案 |
| [British Library](https://www.bl.uk/) | 🟢 有响应 | 页面响应 | 页面可达 | 公共馆藏及数字档案 |
| [Japan National Diet Library](https://www.ndl.go.jp/en/) | 🟢 有响应 | 页面响应 | 页面可达 | 公共馆藏及数字档案 |
| [中国国家图书馆](https://www.nlc.cn/) | 🟢 有响应 | 页面响应 | 页面可达 | 公共馆藏及数字档案 |
| [国家哲学社会科学文献中心](https://www.ncpssd.cn/) | 🟢 有响应 | 页面响应 | 页面可达 | 学术文献，部分需注册 |
| [National Library of Australia · Trove](https://trove.nla.gov.au/) | 🟢 有响应 | 页面响应 | 页面可达 | 公共馆藏联合发现 |
| [arXiv](https://arxiv.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 开放科研预印本 |
| [PubMed Central](https://pmc.ncbi.nlm.nih.gov/) | 🟢 有响应 | 页面响应 | 页面可达 | 科研全文，许可因文章而异 |
| [DOAJ](https://doaj.org/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 开放获取期刊目录 |
| [Zenodo](https://zenodo.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 科研数据与成果，访问按记录 |
| [OpenAlex](https://openalex.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 开放学术元数据 |
| [Crossref](https://www.crossref.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 学术元数据与 DOI |
| [World Bank Open Data](https://data.worldbank.org/) | 🟡 未确认 | 页面响应 | 访问受限或要求验证 | 开放发展数据 |
| [UN Data](https://data.un.org/) | 🟢 有响应 | 页面响应 | 页面可达 | 开放统计数据 |
| [Libby](https://libbyapp.com/) | 🟢 有响应 | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |
| [BorrowBox](https://www.borrowbox.com/) | 🟢 有响应 | 页面响应 | 页面可达 | 凭参与图书馆的借阅证查询 |

<!-- SOURCE_STATUS:END -->

[来源状态详情与检测口径](docs/source-status.md) · [架构与维护](docs/architecture.md)

## 全球知识库动态与社区观察

<!-- COMMUNITY_WATCH:START -->

### 2026-12-25 · 项目升级（北京时间）

本期将监测范围扩展至全球公共图书馆、开放获取科研与公开数据；原单一站点讨论不再作为首页主线。新来源的实际连通性、样例查询结果见当次来源状态快照。

下一期重点关注各馆官方公告、开放馆藏发布、目录变更与可靠的社区反馈。此处不宣称有未经核实的新发布。

<!-- COMMUNITY_WATCH:END -->

[观察历史与筛选口径](docs/community-watch.md)

## 知识类型与访问方式

| 知识资源 | 关注内容 |
| --- | --- |
| 图书与有声书 | 公版、开放许可作品，书目核对、公共借阅条件 |
| 图书馆与数字档案 | 公开目录、数字化馆藏、文化遗产与版本证据 |
| 科研成果 | 开放获取期刊、预印本、科研仓储和学术元数据 |
| 公共数据 | 公开统计数据和可复用的开放数据 |

目录可检索不等于全文开放；部分服务需要借阅证或注册，开放许可也因具体记录而异。所有检测均有时间与网络范围。

## 版次示例：《海国图志》

> **目标版本：魏源《海国图志》 · 1852 年 · 百卷本**
>
> **馆藏书目**：[神户大学藏本记录](https://ci.nii.ac.jp/ncid/BC14741083)，用于核对出版年份和卷数。
>
> **现存扫描**：[国图藏百卷本影像索引（卷 1–100）](docs/haiguo-tuzhi-1852.md)，逐卷链接到维基共享资源的文件说明页。
>
> **在线转录**：[维基文库卷一百](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100)，是可查阅的正文，不当作同一刻本的影像。

**另一个版次：** [中央研究院著录的 1847 年六十卷本](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015)。同名不等于同版。


## 跨源书目检索

输入书名或 ISBN 并排核对自动接入的公开书目；结果区分可读、可借、有声版本及阅读未核实。其他监测来源目前仅检查页面响应，不代表全文或检索功能已经测通。

使用 Python 3.10+，在项目目录运行：

```sh
python -m pip install -r requirements.txt
python probe.py
```

打开[本地查询界面](http://127.0.0.1:8765)，试搜 `The Federalist Papers` 或 `9780451528810`。查询使用运行电脑的网络。

## 贡献者与贡献

<img src="docs/assets/participation-zh.svg" width="880" alt="after-anna · 发现来源、核对证据、反馈更新">

由 [@zeyuShawn](https://github.com/zeyuShawn) 发起。欢迎提交公共知识来源、馆藏核验和改进建议。[贡献指南](CONTRIBUTING.md) · [项目缘起与数字知识保存](docs/anna-archive-seeding.md)。

## 许可证

项目代码采用 [MIT 许可证](LICENSE)。第三方书目及内容适用各来源的许可。

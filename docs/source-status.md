# 来源状态

[返回首页](../README.md) · [English](source-status.en.md)

这是探针运行网络上的一次快照，不代表其他网络同样可达。样例检索、页面响应和数据接口是三种不同的检测，不可互相替代。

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

可在本地应用中重新检测。维护者可运行 `python probe.py --refresh-readme` 同步更新中英文详情页和首页状态表。

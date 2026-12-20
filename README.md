<p align="center">
  <img src="docs/assets/hero-zh.png" width="880" alt="Anna’s Rebirth · 安娜的档案保存与跨源查询">
</p>
<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

社区档案保存与跨源书目核对：帮助档案多留一份副本，也帮你确认找到的是不是要查的那一版。

## 先选一条路

- **[参与档案保存 →](docs/anna-archive-seeding.md)**　按可用硬盘空间选择任务，也可以核对教程、提交来源报告。
- **[核对一本书的版次 ↓](#版次示例海国图志)**　不用安装，先看书目、扫描与转录如何互相印证。

## 版次示例：《海国图志》

> **目标版本：魏源《海国图志》 · 1852 年 · 百卷本**
>
> **馆藏书目**：[神户大学藏本记录](https://ci.nii.ac.jp/ncid/BC14741083)，用于核对出版年份和卷数。
>
> **现存扫描**：[中国国家图书馆藏卷四十八](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf)，只证明该卷可查，不是整套扫描。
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

## 来源与可用状态

<!-- SOURCE_STATUS:START -->

最近一次实测 2026-12-20 06:40:26 UTC。状态来自运行探测的网络。

共 25 项检测：7/7 项样例检索返回书目；另有 17 项页面检测、1 项数据接口检测。

<!-- SOURCE_STATUS:END -->

页面响应仅代表入口可达，不代表可搜索或可借阅。 **[查看完整来源状态](docs/source-status.md)** · [架构与维护](docs/architecture.md)

## 社区观察

[查看 Reddit 热帖与评论摘要](docs/community-watch.md) · 公开讨论和实测分开记录。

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

# 架构与维护

[返回首页](../README.md) · [English](#architecture-and-maintenance)

![after-anna：知识来源、探测与核验、展示](assets/project-architecture-zh.svg)

- **来源目录**：`sites.py` 登记全球图书馆、数字档案、开放科研与公开数据的官方入口。
- **状态监测**：`probe.py` 对登记来源做页面检测或固定样例书目检索；页面连通性和服务能力独立记录。正常网页入口可达即标绿，固定样例检索、公开内容或数据接口另行记录；仅标题、空白、验证限制标黄；自动 HTML 无法识别的公开入口可进行浏览器复核，单独记录时间和结果，不绕过验证；停服公告或两次失败标红；未检测标灰。公开样例只验证指定内容，不代表所有全文可下载。历史服务只观察公告和网页响应，不执行检索、登录或下载。双语首页、详情页与静态站共享同一探测快照。
- **书目检索**：本地浏览器 → `/api/search` → `adapters.py` → `catalog.py` → 版次分组。只有有来源明确返回的 ISBN 才算精确匹配。部分开放目录目前仅监测页面。
- **社区观察**：官方公告、开放馆藏更新和可核实社区信息经人工筛选后同步首页，不将评论当作实测结果。

```sh
python -m unittest discover -s tests
python probe.py --refresh-readme
python historical_watch.py
python probe.py --sync-community
python docs/reading-build/build.py README.md
```

静态站由 `docs/reading-build/build.py` 从公开来源 JSON、历史观察 JSON 与 README 社区摘要生成：首页 `docs/index.html`、状态监测 `status.html`、资源目录 `catalog.html`、社区动态 `community.html`、保护专题 `save-anna.html` 和关于 `about.html`；所有页面内嵌样式和筛选逻辑，不调用 GitHub 或第三方脚本。下载 `docs/offline.html` 可离线阅读所有板块。来源链接仍需符合各自网站的访问条件。

`status_model.py` 统一历史记录与公共来源在六列表格中的呈现；历史记录原始 JSON 独立保存；资源目录包含单独标识的历史／社区观察分类，不计为已核实公共馆藏。链接与探测共用既有观测端点注册表 `legacy_sources.py`。自动检查和人工证据保持各自的时间。每日运行历史探测后会重绘双语 README 与详情页的统一状态表；目录日增量由 `docs/catalog-edition.json` 随快照更新。

## Architecture and maintenance

[Back to README](../README.en.md)

![after-anna: sources, checks and verification, publication](assets/project-architecture-en.svg)

- **Registry:** `sites.py` records official public library, archive, open research and data endpoints.
- **Monitoring:** `probe.py` separates entrance reachability from functional evidence. Green requires a normal, content-bearing entrance page; sample search, public sample content or data API evidence is recorded separately; a fresh browser retest can confirm a public page when HTML alone is inconclusive; blank, restricted or inconclusive evidence stays amber, shutdown notices or repeated failures red, unchecked gray. This is not a guarantee of all items or regions. Historical services are observed only at the page level. Both READMEs, detail pages and the website share a dated snapshot.
- **Catalog search:** local browser → `/api/search` → `adapters.py` → `catalog.py` → edition grouping. Exact ISBN matches require source-supplied identifiers. Some catalog entries are page-monitor-only.
- **Community watch:** official notices, open collection updates and verifiable commentary are curated separately from measurements.

The multi-page observatory is built with `python docs/reading-build/build.py README.md` from the verified source snapshots and community digest. The generated home, status, catalog, community, protection and about pages use inline CSS and local filtering; `docs/offline.html` contains every section in a standalone file. Historical checks and public sources share one status table; catalog cards explicitly distinguish historical/community observations from verified public resources. The existing observation endpoint registry is shared between probes and presentation. Rebuild all pages after refreshing both snapshots. `docs/catalog-edition.json` tracks daily additions without inventing new launches. External resources have their own access conditions.

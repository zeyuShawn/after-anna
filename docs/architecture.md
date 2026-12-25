# 架构与维护

[返回首页](../README.md) · [English](#architecture-and-maintenance)

![after-anna：知识来源、探测与核验、展示](assets/project-architecture-zh.svg)

- **来源目录**：`sites.py` 登记全球图书馆、数字档案、开放科研与公开数据的官方入口。
- **状态监测**：`probe.py` 对登记来源做页面检测或固定样例书目检索；页面响应、样例命中、访问受限均分别记录。双语首页和详情页共享一次探测快照。
- **书目检索**：本地浏览器 → `/api/search` → `adapters.py` → `catalog.py` → 版次分组。只有有来源明确返回的 ISBN 才算精确匹配。部分开放目录目前仅监测页面。
- **社区观察**：官方公告、开放馆藏更新和可核实社区信息经人工筛选后同步首页，不将评论当作实测结果。

```sh
python -m unittest discover -s tests
python probe.py --refresh-readme
python probe.py --sync-community
```

## Architecture and maintenance

[Back to README](../README.en.md)

![after-anna: sources, checks and verification, publication](assets/project-architecture-en.svg)

- **Registry:** `sites.py` records official public library, archive, open research and data endpoints.
- **Monitoring:** `probe.py` checks pages or sample queries and distinguishes page reachability, bibliographic results and restricted access. Both READMEs and detail pages share a dated snapshot.
- **Catalog search:** local browser → `/api/search` → `adapters.py` → `catalog.py` → edition grouping. Exact ISBN matches require source-supplied identifiers. Some catalog entries are page-monitor-only.
- **Community watch:** official notices, open collection updates and verifiable commentary are curated separately from measurements.

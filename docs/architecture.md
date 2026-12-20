# 架构与维护

[返回首页](../README.md) · [English](#architecture-and-maintenance)

![项目概览：跨源检索、状态监测与社区保存。](assets/project-architecture-zh.png)

- **检索：** 浏览器 → `/api/search` → 来源适配器 → 版次分组 → 书目及来源响应。目标 ISBN 必须有来源返回的标识支持。
- **状态：** `/api/sources` 检测入口；`/api/swarm` 读取种子群历史数据，并在需要时返回 SQLite 快照。README 摘要和完整状态页是同一次手动刷新的快照，不是实时面板。
- **社区：** [保存教程](anna-archive-seeding.md)和 [Issue 模板](../.github/ISSUE_TEMPLATE)提供参与和提报入口，不属于查询服务。

## Architecture and maintenance

[Back to README](../README.en.md)

![Project overview: cross-source search, status monitoring, and community preservation.](assets/project-architecture-en.png)

- **Search:** browser → `/api/search` → source adapters → edition grouping → catalog records and source observations. Exact ISBN matches require identifiers returned by the source.
- **Status:** `/api/sources` checks endpoints; `/api/swarm` reads historical data and can fall back to a SQLite snapshot. README summaries and detailed status pages are snapshots from one manual refresh, not live dashboards.
- **Community:** the [preservation guide](anna-archive-seeding.md) (Chinese) and [issue templates](../.github/ISSUE_TEMPLATE) are separate from the search service.

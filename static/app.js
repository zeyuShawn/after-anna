const $ = (id) => document.getElementById(id);
const stateText = {
  matched: "返回书目",
  page: "页面可达",
  notice: "返回公告页",
  empty: "已查询，无结果",
  protected: "访问受限或要求验证",
  limited: "来源限制请求频率",
  redirected: "入口跳转到其他域名",
  timeout: "查询超时",
  tls: "TLS 证书验证失败",
  data: "数据接口可用",
  failed: "查询失败",
  not_found: "查询入口不存在",
  unexpected: "未识别到有效结果页",
  skipped: "未查到 ISBN 对应的书名",
};
const accessText = {
  read: "可在线阅读",
  catalog: "书目记录 · 阅读未验证",
  record: "版本记录 · 阅读未验证",
  listen: "可在线听",
  borrow: "可尝试借阅",
  checked_out: "已借出",
  restricted: "访问受限",
  scan: "卷四十八扫描件",
  transcription: "卷一百转录",
};
const matchText = { exact: "目标版本", work: "同一作品", title_author: "同名同作者 · 版次待核", candidate: "待核对" };
const swarmSeries = [
  ["healthy_count", "较稳（≥ 3）", "#2e6653"],
  ["fragile_count", "低做种（1–2）", "#8b5a13"],
  ["dead_count", "观测为零", "#963c21"],
];
const historicalExample = [
  {
    title: "海国图志 · 咸丰二年百卷本", author: "魏源", kind: "exact",
    entries: [
      { source: "CiNii Books", endpoint: "神户大学藏", year: 1852, access: "catalog",
        url: "https://ci.nii.ac.jp/ncid/BC14741083" },
      { source: "中国国家图书馆数字影像", endpoint: "Wikimedia Commons", year: 1852, access: "scan",
        url: "https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf" },
    ],
  },
  {
    title: "海国图志 · 道光二十七年六十卷本", author: "魏源", kind: "work",
    entries: [
      { source: "中央研究院数字典藏", year: 1847, access: "catalog",
        url: "https://ccts.sinica.edu.tw/catalog/detail.php?num=0015" },
    ],
  },
  {
    title: "海国图志 · 卷一百", author: "魏源", kind: "work",
    entries: [
      { source: "维基文库", access: "transcription",
        url: "https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100" },
    ],
  },
];

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function externalLink(url, label) {
  const link = element("a", label);
  const target = new URL(url);
  if (target.protocol === "https:") {
    link.href = target.href;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  }
  return link;
}

function displayTime(value) {
  return new Intl.DateTimeFormat("zh-CN", { dateStyle: "short", timeStyle: "short" }).format(new Date(value));
}

function renderGroups(groups) {
  const cards = groups.map((group) => {
    const card = element("article", null, "record");
    const evidence = [group.author, group.isbn ? `ISBN ${group.isbn}` : null].filter(Boolean).join(" · ");
    card.append(element("p", matchText[group.kind], "record-kind"), element("h3", group.title));
    if (evidence) card.append(element("p", evidence, "record-meta"));
    const list = element("ul", null, "record-links");
    for (const entry of group.entries) {
      const row = element("li");
      const tail = [entry.endpoint, entry.publisher, entry.year, accessText[entry.access]].filter(Boolean);
      if (entry.language) tail.push(entry.language);
      if (!group.isbn && entry.isbns?.length) tail.push(`ISBN ${entry.isbns[0]}`);
      row.append(externalLink(entry.url, entry.source), document.createTextNode(` · ${tail.join(" · ")}`));
      if (entry.access_url) row.append(document.createTextNode(" · "), externalLink(entry.access_url, "打开阅读或借阅"));
      list.append(row);
    }
    card.append(list);
    return card;
  });
  $("records").replaceChildren(...cards);
}

function renderObservations(observations, list = $("observations")) {
  if (list.id === "observations") $("source-panel").hidden = observations.length === 0;
  list.replaceChildren(...observations.map((item) => {
    const row = element("li");
    let description = stateText[item.state];
    if (item.state === "matched") {
      if (item.method === "search") description = `样例检索返回 ${item.count} 条`;
      else if (item.title_fallback) description = `按题名找到 ${item.count} 条 · 版次待核`;
      else if (typeof item.exact_count === "number") description = `目标 ISBN ${item.exact_count} 条 · 共返回 ${item.count} 条`;
      else description = `${item.count} 条候选记录`;
    }
    const badge = element("span", description, "state");
    badge.dataset.state = item.state;
    row.append(item.url ? externalLink(item.url, item.source) : element("strong", item.source), badge);
    const detail = [item.endpoint, item.checked_at && displayTime(item.checked_at), item.role].filter(Boolean).join(" · ");
    row.append(element("span", detail, "observation-note"));
    return row;
  }));
}

let activeSearch;
$("search-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const query = $("query").value.trim();
  if (!query) {
    $("query").focus();
    return;
  }
  activeSearch?.abort();
  const request = new AbortController();
  activeSearch = request;
  $("results").hidden = false;
  $("result-title").textContent = `查找「${query}」`;
  $("result-info").textContent = "正在各来源查询…";
  renderGroups([]);
  renderObservations([]);
  try {
    const response = await fetch(`/api/search?${new URLSearchParams({ q: query })}`, { signal: request.signal });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "未能完成查询");
    if (request.signal.aborted) return;
    renderGroups(data.groups);
    renderObservations(data.observations);
    $("result-info").textContent = data.groups.length
      ? `${data.groups.length} 组记录。版次和可读范围以各来源证据为准。`
      : "本次没有可展示的书目。请查看各来源的响应。";
  } catch (error) {
    if (!request.signal.aborted) $("result-info").textContent = `查询中断。 ${error.message}`;
  }
});

$("example").addEventListener("click", () => {
  activeSearch?.abort();
  $("query").value = "魏源 海国图志 1852 百卷本";
  $("results").hidden = false;
  $("result-title").textContent = "《海国图志》1852 年百卷本";
  $("result-info").textContent = "示例 · 整理自可核对的馆藏书目和在线文本。";
  renderGroups(historicalExample);
  renderObservations([]);
  $("results").scrollIntoView({ block: "start" });
});

$("check-sources").addEventListener("click", async () => {
  const button = $("check-sources");
  button.disabled = true;
  $("mirror-info").textContent = "正在检查入口…";
  $("mirror-list").hidden = true;
  try {
    const response = await fetch("/api/sources");
    if (!response.ok) throw new Error("无法读取本地状态接口");
    const { observations } = await response.json();
    renderObservations(observations, $("mirror-list"));
    $("mirror-list").hidden = false;
    $("mirror-info").textContent = "以下为探针运行网络的本次观察。";
  } catch (error) {
    $("mirror-info").textContent = `检查失败。 ${error.message}`;
  } finally {
    button.disabled = false;
  }
});

function drawTrend(points) {
  const canvas = $("swarm-chart");
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  const resolution = window.devicePixelRatio || 1;
  canvas.width = width * resolution;
  canvas.height = height * resolution;
  const context = canvas.getContext("2d");
  context.scale(resolution, resolution);
  const margin = 11;
  const maxValue = Math.max(1, ...points.flatMap((point) => swarmSeries.map(([key]) => point[key])));
  const times = points.map((point) => new Date(point.ts).getTime());
  const duration = (times.at(-1) - times[0]) || 1;
  context.strokeStyle = "#cfc8b8";
  for (let step = 0; step <= 3; step++) {
    const y = margin + (height - 2 * margin) * (step / 3);
    context.beginPath();
    context.moveTo(margin, y);
    context.lineTo(width - margin, y);
    context.stroke();
  }
  for (const [key, , color] of swarmSeries) {
    context.strokeStyle = color;
    context.fillStyle = color;
    context.lineWidth = 2;
    context.beginPath();
    points.forEach((point, index) => {
      const x = margin + (width - 2 * margin) * ((times[index] - times[0]) / duration);
      const y = height - margin - (height - 2 * margin) * (point[key] / maxValue);
      if (index === 0) context.moveTo(x, y);
      else context.lineTo(x, y);
      if (points.length === 1) context.fillRect(x - 2, y - 2, 4, 4);
    });
    context.stroke();
  }
}

let latestTrend = [];
$("refresh-swarm").addEventListener("click", async () => {
  const button = $("refresh-swarm");
  button.disabled = true;
  $("swarm-info").textContent = "正在读取做种观测…";
  try {
    const response = await fetch("/api/swarm");
    if (!response.ok) throw new Error("无法读取本地状态接口");
    const { state, points } = await response.json();
    if (!points.length) {
      $("swarm-info").textContent = stateText[state] || "暂无做种观测。";
      $("swarm-data").hidden = true;
      latestTrend = [];
      return;
    }
    const latest = points.at(-1);
    const old = Date.now() - new Date(latest.ts).getTime() > 2 * 60 * 60 * 1000;
    $("swarm-info").textContent = `${state === "cached" ? "刷新失败 · 上次快照" : old ? "上游数据已超过 2 小时" : "最近观测"} · ${displayTime(latest.ts)}`;
    $("swarm-metrics").replaceChildren(...swarmSeries.map(([key, label, color]) => {
      const node = element("div", null, "metric");
      node.style.color = color;
      node.append(element("strong", latest[key].toLocaleString("zh-CN")), element("span", label));
      return node;
    }));
    $("swarm-data").hidden = false;
    latestTrend = points;
    drawTrend(latestTrend);
  } catch (error) {
    $("swarm-info").textContent = `刷新失败。 ${error.message}`;
  } finally {
    button.disabled = false;
  }
});
window.addEventListener("resize", () => {
  if (latestTrend.length) drawTrend(latestTrend);
});

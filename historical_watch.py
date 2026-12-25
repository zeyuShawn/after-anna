"""Neutral legacy service monitoring, separate from the lawful resource directory.
Only public page responsiveness and aggregate preservation statistics are observed.
No search, sign-in, file transfer, or mirror recommendation is performed.
"""
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
from adapters import timestamp, download, UpstreamError
from probe import check_entrance, split_marked_block
from sites import STATE_LABELS, ENGLISH_STATE_LABELS

ROOT = Path(__file__).resolve().parent
LEGACY = [
  [
    "LibGen — .bz",
    "https://libgen.bz/"
  ],
  [
    "LibGen — .vg",
    "https://libgen.vg/"
  ],
  [
    "Z-Library",
    "https://z-library.sk/"
  ],
  [
    "WeLib",
    "https://welib.gl/"
  ],
  [
    "My Anonamouse",
    "https://www.myanonamouse.net/"
  ],
  [
    "Anna’s Archive",
    "https://annas-archive.gl/"
  ],
  [
    "Anna’s Archive — .pk",
    "https://annas-archive.pk/"
  ],
  [
    "Anna’s Archive — .gd",
    "https://annas-archive.gd/"
  ],
  [
    "Anna’s Archive Mirror Index",
    "https://annas-archive.info/"
  ],
  [
    "Open SLUM",
    "https://open-slum.org/"
  ],
  [
    "Open SLUM 2.0",
    "https://open-slum.pages.dev/"
  ],
  [
    "Libmirror",
    "https://libmirror.com/"
  ],
  [
    "bence 做种观测",
    "https://aa.bence.gay/"
  ],
  [
    "bence 历史数据",
    "https://aa.bence.gay/api/history?range=24h"
  ],
  [
    "ATor",
    "https://project-elyx.github.io/ATor/"
  ],
  [
    "r/trackers",
    "https://www.reddit.com/r/trackers/"
  ],
  [
    "r/Piracy",
    "https://www.reddit.com/r/Piracy/"
  ],
  [
    "r/Annas_Archive",
    "https://www.reddit.com/r/Annas_Archive/"
  ]
]
MANUAL = {"date": "2026-12-26 01:05 (UTC+8); 2026-12-23 18:28 (UTC+8)", "zh": "🟢 人工反馈：特定网络可访问（此前可登录）", "en": "🟢 Manual report: accessible on a specific network (login previously worked)"}

def observe_legacy(pair):
    name, url = pair
    row = check_entrance(name, urlsplit(url).hostname, url)
    # No operational link or retrieved page content is published.
    return {k: row[k] for k in ("source", "state", "checked_at")}

def save_anna():
    check = observe_legacy(("Save Anna", "https://saveanna.org/"))
    latest = ROOT / "docs" / "historical-watch.json"
    previous = json.loads(latest.read_text(encoding="utf-8")).get("save_anna", {}) if latest.exists() else {}
    snapshot = previous.get("snapshot")
    try:
        raw, _ = download("https://saveanna.org/data/swarm_triage.json", 30_000_000, 15)
        stats = json.loads(raw)["stats"]
        keys = ("total", "dead", "critical", "endangered", "healthy")
        values = {k: int(stats[k]) for k in keys}
        if any(v < 0 for v in values.values()) or sum(values[k] for k in keys[1:]) != values["total"]:
            raise ValueError("inconsistent totals")
        snapshot = {**values, "scrape_time": str(stats["scrape_time"])}
    except (UpstreamError, ValueError, KeyError, TypeError):
        pass
    return {**check, "snapshot": snapshot}

def icon(state):
    if state in ("page", "notice", "data"): return "🟢"
    if state in ("failed", "timeout", "tls", "not_found"): return "🔴"
    return "🟡"

def render_legacy(data, en=False):
    lines = [
        "Historical monitoring, not a download directory. Automatic page checks describe only the probing network." if en else "历史观察，不是下载目录。自动探测仅代表探测网络；公告页不代表服务恢复。",
        "",
        "| Service | Overall | Automatic observation | Manual evidence |" if en else "| 历史服务或观察项目 | 综合判断 | 自动探测 | 人工反馈 |",
        "| --- | --- | --- | --- |",
    ]
    for row in data["legacy"]:
        name, state = row["source"], row["state"]
        dot = icon(state)
        manual = "—"
        if name == "Z-Library":
            manual = MANUAL["en" if en else "zh"] + " · " + MANUAL["date"]
            if dot != "🟢":
                dot = "🟡"
        label = (ENGLISH_STATE_LABELS if en else STATE_LABELS)[state]
        lines.append(f"| {name} | {dot} | {icon(state)} {label} · {row['checked_at']} | {manual} |")
    lines.extend(["", "Manual feedback is date-specific and not independently verified; a failed probe is not a global outage." if en else "人工反馈不是本次独立测试；探测失败不等于全球停服，登录也不等同于所有功能可用。"])
    return "\n".join(lines)

def render_save(data, en=False):
    r = data["save_anna"]
    title = ("Save Anna is an independent community preservation dashboard, not an official restoration announcement." if en else "Save Anna 是独立社区档案保存看板，不是原服务恢复的官方公告。")
    label = (ENGLISH_STATE_LABELS if en else STATE_LABELS)[r["state"]]
    lines = [title, "", "**[Save Anna](https://saveanna.org/)**",
             "", f"**{('Page check' if en else '网站检测')}** {icon(r['state'])} {label} · {r['checked_at']}"]
    s = r.get("snapshot")
    if s:
        lines.extend(["", f"**{('Dashboard data timestamp' if en else '看板数据时间')}** {s['scrape_time']}", "",
            "| Total | Dead | Critical | Endangered | Healthy |" if en else "| 总计 | 死种 | 濒危 | 风险 | 健康 |",
            "| ---: | ---: | ---: | ---: | ---: |",
            "| " + " | ".join(f"{s[k]:,}" for k in ("total","dead","critical","endangered","healthy")) + " |"])
    lines.extend(["", "Published aggregate counts, not file counts or proof of restored service. If a new snapshot cannot be verified, its previous timestamp is retained." if en else "第三方公布的聚合种群统计，不是文件数，也不是原站恢复证据；新数据未能核实时保留上一快照的实际时间。"])
    return "\n".join(lines)

def main():
    with ThreadPoolExecutor(max_workers=8) as pool:
        legacy = list(pool.map(observe_legacy, LEGACY))
    data = {"legacy": legacy, "save_anna": save_anna(), "manual": MANUAL}
    updates = []
    for en, filename in [(False,"README.md"),(True,"README.en.md")]:
        path = ROOT / filename
        text = path.read_text(encoding="utf-8")
        for kind, content in [("LEGACY_WATCH",render_legacy(data,en)),("SAVE_ANNA",render_save(data,en))]:
            before, _, after = split_marked_block(text,kind)
            text = before + "\n\n" + content + "\n\n" + after
        updates.append((path,text))
    for path, text in updates:
        path.write_text(text,encoding="utf-8")
    (ROOT/"docs/historical-watch.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"legacy_count":len(legacy),"save_anna":data["save_anna"]},ensure_ascii=False))

if __name__ == "__main__":
    main()

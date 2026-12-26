"""Shared presentation model for public and historical source observations.

Historical records share the monitoring table, not the public-resource catalog.
Only known public community pages are external links for historical entries.
Other names link to their timestamped observation in the public status page.
"""
from hashlib import sha256
from sites import ENGLISH_STATE_LABELS, STATE_LABELS

RESPONDED = {"matched", "empty", "page", "notice", "data"}
FAILED = {"failed", "timeout", "tls", "not_found"}
STATUS_PAGE = "https://zeyushawn.github.io/after-anna/status.html"
COMMUNITIES = {f"r/{name}": f"https://www.reddit.com/r/{name}/" for name in
               ("trackers", "Piracy", "Annas_Archive")}


def connectivity(state):
    return "🟢" if state in RESPONDED else "🔴" if state in FAILED else "🟡"


def observation_id(name):
    return "observation-" + sha256(name.encode("utf-8")).hexdigest()[:12]


def legacy_rows(historical, *, en=False):
    labels = ENGLISH_STATE_LABELS if en else STATE_LABELS
    manual = historical.get("manual", {})
    rows = []
    for item in historical.get("legacy", []):
        name, state = item["source"], item["state"]
        actual = connectivity(state)
        overall = actual
        method = "Automatic page response" if en else "自动页面响应"
        result = f"{actual} {labels.get(state, state)} · {item['checked_at']}"
        if state == "notice":
            result += " (service recovery not verified)" if en else "（未验证服务恢复）"
        if name == "Z-Library" and manual.get("date") and manual.get("en" if en else "zh"):
            method += " + manual report" if en else " + 人工反馈"
            result += "；" + manual["en" if en else "zh"] + " · " + manual["date"]
            if actual != "🟢":
                overall = "🟡"
        aid = observation_id(name)
        is_community = name in COMMUNITIES
        url = COMMUNITIES.get(name, STATUS_PAGE + "#" + aid)
        purpose = ("Public community observation" if is_community else "Historical availability observation") if en else (
            "社区公开动态观察" if is_community else "历史可用性观测")
        rows.append({"name": name, "url": url, "external": is_community, "anchor": aid,
                     "icon": overall, "actual_icon": actual, "method": method,
                     "result": result, "purpose": purpose, "state": state,
                     "kind": "community" if is_community else "legacy",
                     "checked_at": item["checked_at"]})
    return rows


def legacy_markdown_rows(historical, *, en=False):
    names = {"🟢": "Responded", "🟡": "Inconclusive", "🔴": "Failed"} if en else {
        "🟢": "有响应", "🟡": "未确认", "🔴": "检测失败"}
    return [
        f"| [{r['name']}]({r['url']}) | {r['icon']} {names[r['icon']]} | {r['method']} | {r['result']} | {r['purpose']} |"
        for r in legacy_rows(historical, en=en)
    ]

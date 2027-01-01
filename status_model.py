"""Shared presentation model for public and historical source observations.

Historical records share the status table and a distinct catalog category.
Direct links identify the existing observation endpoints; they do not certify rights,
functionality, or recommend downloading material.
"""
from hashlib import sha256
from sites import ENGLISH_STATE_LABELS, STATE_LABELS
from legacy_sources import LEGACY_ENDPOINTS

RESPONDED = {"matched", "empty", "page", "notice", "data"}
FAILED = {"failed", "timeout", "tls", "not_found"}
STATUS_PAGE = "https://zeyushawn.github.io/after-anna/status.html"
COMMUNITIES = {f"r/{name}": f"https://www.reddit.com/r/{name}/" for name in
               ("trackers", "Piracy", "Annas_Archive")}


# Context only: historical services may contain unlicensed material. These
# descriptions classify the observations, not recommend access or certify rights.
LEGACY_META = {
    "LibGen — .bz": ("books", "电子书与文献索引", "图书、学术文献的历史索引服务；馆藏授权与全文可用性未核实。", "Historical book and academic literature index; rights and full-text availability unverified."),
    "LibGen — .vg": ("books", "电子书与文献索引", "LibGen 的另一历史端点；图书及学术文献索引，授权与全文可用性未核实。", "Another historical LibGen endpoint; book and academic literature index, rights and full-text availability unverified."),
    "Z-Library": ("books", "数字图书馆", "电子书与文献目录；登录状态因网络而异，馆藏授权未核实。", "Digital book and literature catalog; login access may vary by network, rights unverified."),
    "WeLib": ("books", "数字图书馆", "电子书及文献目录类服务；馆藏范围、授权与访问条件未核实。", "Digital book and literature catalog; collection scope, rights and access unverified."),
    "My Anonamouse": ("books", "图书交流社区", "会员制电子书、有声读物交流社区；访问受限，馆藏授权未核实。", "Membership-based ebook and audiobook community; restricted access, rights unverified."),
    "Anna’s Archive": ("books", "聚合文献索引", "历史图书、论文与馆藏元数据聚合索引；原检索功能及授权未核实。", "Historical aggregated index of books, papers and collection metadata; search function and rights unverified."),
    "Anna’s Archive — .pk": ("books", "聚合文献索引", "原聚合文献索引的历史端点；页面响应不代表原检索功能恢复。", "Historical endpoint of the aggregated literature index; a page response does not verify search recovery."),
    "Anna’s Archive — .gd": ("books", "聚合文献索引", "原聚合文献索引的历史端点；页面响应不代表原检索功能恢复。", "Historical endpoint of the aggregated literature index; a page response does not verify search recovery."),
    "Anna’s Archive Mirror Index": ("monitoring", "档案服务观察", "相关服务的历史入口索引；独立观察，不核验或推荐镜像。", "Historical index of related services; observational record, no mirror verification or recommendation."),
    "Open SLUM": ("monitoring", "档案服务监测", "第三方影子图书馆服务在线状态监测；记录端点响应变化。", "Third-party shadow-library uptime monitoring; tracks endpoint response changes."),
    "Open SLUM 2.0": ("monitoring", "档案服务监测", "Open SLUM 的非官方监测页面；观察不同服务的连通性，不代表馆藏可用。", "Unofficial Open SLUM monitoring page; endpoint connectivity is not collection availability."),
    "Libmirror": ("monitoring", "档案服务监测", "独立文献服务状态看板；记录站点响应与变动，不托管馆藏文件。", "Independent literature-service status board; reports endpoint changes and does not host collection files."),
    "bence 做种观测": ("monitoring", "数字保存统计", "社区档案保存的聚合网络状态统计；仅用于长期趋势观察。", "Aggregate community archive-preservation network statistics; trend observation only."),
    "bence 历史数据": ("monitoring", "数字保存统计", "保存网络历史统计接口；观察时序数据的响应，不代表原档案服务恢复。", "Preservation-network historical statistics endpoint; response does not indicate service recovery."),
    "ATor": ("monitoring", "数字保存统计", "第三方档案保存网络健康观察与聚合统计项目；仅记录状态。", "Third-party archive-preservation network health and aggregate statistics project; status observation only."),
    "r/trackers": ("community", "社区讨论", "Reddit 社区：网络资源生态、服务状态和社区动态讨论。", "Reddit community discussing network-resource ecosystems, service status and community developments."),
    "r/Piracy": ("community", "社区讨论", "Reddit 社区：数字内容获取、版权和网络资源相关讨论。", "Reddit community discussing digital-content access, copyright and online resources."),
    "r/Annas_Archive": ("community", "社区讨论", "Reddit 社区：Anna’s Archive 相关消息、服务变化和数字保存讨论。", "Reddit community discussing Anna's Archive news, service changes and digital preservation."),
}


def connectivity(state):
    return "🟢" if state in RESPONDED else "🔴" if state in FAILED else "🟡"


SERVICE_LABELS = {
    "🟢": ("正常网页可达", "Page opens normally"),
    "🟡": ("受限／待确认", "Restricted / unconfirmed"),
    "🔴": ("网页异常", "Page unavailable"),
    "⚪": ("未检测", "Not checked"),
}


def browser_evidence(row):
    """A fresh visible-page retest can resolve an inconclusive HTML-only check."""
    checked = row.get("browser_checked_at", "")
    base = row.get("page_checked_at", row.get("checked_at", ""))
    return row.get("browser_state") if checked and base and checked >= base and checked[:10] == base[:10] else None


def service_icon(row):
    """Access-status badge: normal entrance page, not universal feature availability."""
    state = row.get("page_state", row.get("state") if row.get("method", "page") == "page" else None)
    if state == "notice":
        return "🔴"
    if state in FAILED and max(row.get("attempts", 1), row.get("page_attempts", 1)) >= 2:
        return "🔴"
    if state == "page" or (state == "unexpected" and browser_evidence(row) == "page"):
        return "🟢"
    if not state or state == "skipped":
        return "⚪"
    return "🟡"


def service_label(icon, en=False):
    return SERVICE_LABELS[icon][int(en)]


def reachability(row, en=False):
    state = row.get("page_state", row.get("state") if row.get("method", "page") == "page" else None)
    browser = browser_evidence(row)
    if state == "unexpected" and browser in {"page", "protected"}:
        label = ("Browser page opens" if browser == "page" else "Browser verification required") if en else ("浏览器正常打开" if browser == "page" else "浏览器要求验证")
        return label + " · " + row["browser_checked_at"].replace("T", " ").replace("+00:00", " UTC")
    if state in {"page", "notice", "matched", "empty", "data", "sample"}:
        return "Page responds" if en else "网页有响应"
    if state in FAILED:
        return "Page check failed" if en else "网页探测失败"
    if state in {"protected", "limited", "redirected"}:
        return "Restricted / redirect" if en else "受限／跳转"
    return "Not confirmed" if en else "未确认"


def observation_id(name):
    return "observation-" + sha256(name.encode("utf-8")).hexdigest()[:12]


def legacy_rows(historical, *, en=False):
    labels = ENGLISH_STATE_LABELS if en else STATE_LABELS
    manual = historical.get("manual", {})
    rows = []
    for item in historical.get("legacy", []):
        name, state = item["source"], item["state"]
        actual = connectivity(state)
        overall = service_icon(item)
        method = "Automatic page response" if en else "自动页面响应"
        result = f"{labels.get(state, state)} · {item['checked_at']}" + (f" · {item['attempts']} " + ("attempts" if en else "次探测") if item.get("attempts", 1) > 1 else "")
        if state == "notice":
            result += " (service recovery not verified)" if en else "（未验证服务恢复）"
        if name == "Z-Library" and manual.get("date") and manual.get("en" if en else "zh"):
            method += " + manual report" if en else " + 人工反馈"
            result += "；" + manual["en" if en else "zh"] + " · " + manual["date"]
            if state not in {"notice", "page"}:
                overall = "🟡"
        aid = observation_id(name)
        is_community = name in COMMUNITIES
        url = LEGACY_ENDPOINTS.get(name, STATUS_PAGE + "#" + aid)
        group, tag, purpose_zh, purpose_en = LEGACY_META.get(name, ("monitoring", "档案服务观察", "服务页面与状态记录；具体功能、馆藏及授权未核实。", "Service page and status record; functionality, collections and rights unverified."))
        purpose = purpose_en if en else purpose_zh
        rows.append({"name": name, "url": url, "external": name in LEGACY_ENDPOINTS, "anchor": aid,
                     "icon": overall, "actual_icon": actual, "reachability": reachability(item, en), "method": method,
                     "result": result, "purpose": purpose, "state": state, "group": group, "tag": tag,
                     "observed": labels.get(state, state) + ((" (service recovery not verified)" if en else "（未验证服务恢复）") if state == "notice" else ""),
                     "manual_report": manual.get("en" if en else "zh") if name == "Z-Library" and manual.get("date") else None,
                     "manual_date": manual.get("date") if name == "Z-Library" else None,
                     "kind": "community" if is_community else "legacy",
                     "checked_at": item["checked_at"]})
    return rows


def legacy_markdown_rows(historical, *, en=False):
    names = {icon: service_label(icon, en) for icon in SERVICE_LABELS}
    return [
        f"| [{r['name']}]({r['url']}) | {r['icon']} {names[r['icon']]} | {r['reachability']} | {r['method']} | {r['result']} | {r['purpose']} |"
        for r in legacy_rows(historical, en=en)
    ]

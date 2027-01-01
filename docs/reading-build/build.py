#!/usr/bin/env python3
"""Render the multi-page GitHub Pages observatory and self-contained offline edition.
All content is generated from the same checked snapshots as the bilingual README.
Run: python docs/reading-build/build.py README.md [snapshot-label]
"""
import datetime as dt
import html
import json
import pathlib
import re
import sys
from urllib.parse import quote, urlsplit

ROOT = pathlib.Path(__file__).resolve().parent
DOCS = ROOT.parent
REPO = DOCS.parent
sys.path.insert(0, str(REPO))
from sites import SITES, ARCHIVES, STATE_LABELS
from status_model import connectivity, service_icon, service_label, reachability, browser_evidence, legacy_rows, COMMUNITIES

esc = html.escape
CST = dt.timezone(dt.timedelta(hours=8))
source = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else REPO / "README.md").read_text(encoding="utf-8")
ref = sys.argv[2] if len(sys.argv) > 2 else "公开项目快照"
raw = json.loads((DOCS / "source-status.json").read_text(encoding="utf-8"))
historical = json.loads((DOCS / "historical-watch.json").read_text(encoding="utf-8"))
archives = {r["url"]: r for r in ARCHIVES}
registered = {s.url: s for s in SITES}
GROUPS = [
    ("books", "电子书与公共馆藏", "公版书、图书馆、手稿"),
    ("newspapers", "历史报刊", "报纸 PDF、OCR、期刊"),
    ("visual", "地图与视觉档案", "历史地图、博物馆图像"),
    ("scholarship", "学术与开放数据", "论文、数据、元数据"),
    ("government", "政府与历史档案", "官方文件、国家档案"),
    ("media", "自然史与影音", "科学史、历史影像"),
]
groups = {key: label for key, label, _ in GROUPS}
HISTORY_GROUPS = (
    ("history-books", "历史图书与文献服务"),
    ("history-monitoring", "档案服务与保存监测"),
    ("history-community", "社区讨论"),
)
HISTORY_GROUP_MAP = {"books":"history-books", "monitoring":"history-monitoring", "community":"history-community"}
archive_groups = {"历史报刊": "newspapers", "地图与地理": "visual", "博物馆与图像": "visual",
                  "公共馆藏与手稿": "books", "政府与历史档案": "government",
                  "开放学术文献": "scholarship", "自然史与科学史": "media", "历史影音": "media"}
base_groups = {
    "Wikimedia Commons": "visual", "国家哲学社会科学文献中心": "scholarship",
    "arXiv": "scholarship", "PubMed Central": "scholarship", "DOAJ": "scholarship",
    "Zenodo": "scholarship", "OpenAlex": "scholarship", "Crossref": "scholarship",
    "World Bank Open Data": "scholarship", "UN Data": "scholarship",
    "LibriVox": "media",
}
base_fees = {
    "Project Gutenberg": "免费 · 公版", "LibriVox": "免费 · 公版", "Standard Ebooks": "免费 · 公版",
    "Wikisource": "免费 · 开放文本", "Wikimedia Commons": "免费 · 逐件许可",
    "arXiv": "免费 · 逐件许可", "PubMed Central": "免费全文 · 逐件许可",
    "DOAJ": "免费检索", "Zenodo": "免费检索 · 逐件许可",
    "OpenAlex": "免费检索", "Crossref": "免费检索", "World Bank Open Data": "免费 · 开放数据",
    "UN Data": "免费 · 开放数据", "Libby": "授权借阅 · 需读者证",
    "BorrowBox": "授权借阅 · 需读者证", "Internet Archive": "免费专区／授权借阅",
    "Open Library": "免费检索／授权借阅", "HathiTrust": "免费检索／按权限阅读",
}
ICON_DATA = {"🟢": ("green", service_label("🟢")), "🟡": ("amber", service_label("🟡")), "🔴": ("red", service_label("🔴")), "⚪": ("gray", service_label("⚪"))}
METHODS = {"page": "页面响应", "search": "样例检索", "data": "数据接口", "sample": "公开样例内容"}


def safe_https(url):
    try:
        p = urlsplit(url)
        return p.scheme == "https" and p.hostname and not p.username and not p.password and not p.port
    except (TypeError, ValueError):
        return False


def external(label, url, *, cls="", title=""):
    assert safe_https(url), f"Invalid external URL: {url}"
    return f'<a class="{esc(cls)}" href="{esc(url, quote=True)}" target="_blank" rel="noopener noreferrer"{f" title={chr(34)}{esc(title, quote=True)}{chr(34)}" if title else ""}>{esc(label)}</a>'


def date_cst(value):
    if not value:
        return "时间未标明"
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(CST).strftime("%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return str(value)


def state_html(icon, label=None):
    cls, default = ICON_DATA[icon]
    return f'<span class="state {cls}"><i aria-hidden="true"></i>{esc(label or default)}</span>'


public = []
seen = set()
for item in raw:
    url = item["url"]
    assert url in registered and safe_https(url) and url not in seen, f"Unregistered or duplicate source: {url}"
    seen.add(url)
    assert item["state"] in STATE_LABELS
    meta = archives.get(url, {})
    group = archive_groups.get(meta.get("category"), base_groups.get(item["source"], "books"))
    name = item["source"]
    result = STATE_LABELS[item["state"]]
    if item["state"] in ("matched", "data"):
        result += f"（{item['count']} {'条' if item['state'] == 'matched' else '个观测点'}）"
    if item["state"] == "notice":
        result += "（未验证服务恢复）"
    method = METHODS[item["method"]]
    if browser_evidence(item):
        method += "＋浏览器复核"
        result = "自动：" + result
    if item.get("sample_label"):
        method += " · " + item["sample_label"] + " (" + item["endpoint"] + ")"
    if item["method"] == "search" and item.get("endpoint") not in (None, urlsplit(url).hostname, urlsplit(url).hostname.removeprefix("www.")):
        method += "（" + item["endpoint"] + "）"
    public.append(dict(name=name, url=url, group=group, category=groups[group], kind="public",
                       tag=meta.get("category", groups[group]), icon=service_icon(item), reachability=reachability(item) + ("（2 次探测）" if item.get("page_attempts",1)>1 else ""),
                       method=method, result=result, purpose=item["role"], checked_at=max(item["checked_at"], item.get("browser_checked_at", "")),
                       fee=meta.get("fee", base_fees.get(name, "访问与费用按馆藏条件")),
                       format=meta.get("format", item["role"]),
                       evidence=meta.get("evidence", "")))
assert public and seen == set(registered), "Snapshot and registered sources differ; refresh the source data first."
legacy = legacy_rows(historical)
save = historical["save_anna"]
snapshot = save.get("snapshot")
counts = {c: sum(r["icon"] == c for r in public) for c in ICON_DATA}
stamp = date_cst(max(r["checked_at"] for r in public))
day = stamp[:10]
nall = len(public) + len(legacy)

# Keep the daily catalog change counter correct across rebuilds and daily additions.
edition_path = DOCS / "catalog-edition.json"
old = json.loads(edition_path.read_text(encoding="utf-8")) if edition_path.exists() else {}
current = [r["url"] for r in public]
added = set(current) - set(old.get("urls", current))
if old.get("date") == day:
    added |= set(old.get("added_urls", []))
edition = {"date": day, "urls": current, "added_urls": [u for u in current if u in added]}
added_count = len(edition["added_urls"])

# Community copy is untrusted. Escape all text and preserve only vetted institutional references.
evidence_urls = {a["evidence"] for a in ARCHIVES if safe_https(a["evidence"])}
VERIFIED_HOSTS = {"blogs.loc.gov", "www.loc.gov", "guides.loc.gov", "lil.law.harvard.edu", "ahcwyo.org", "www.uwyo.edu"}
VERIFIED_URLS = {'https://www.jacar.go.jp/english/termsofuse.html', 'https://www.delpher.nl/over-delpher/gebruiksvoorwaarden', 'https://www.eqs-news.com/news/corporate/springer-nature-restores-research-content-access-following-cybersecurity-incident/9efa42ba-e0b3-48a1-942e-470fe08d3a1b_en'} | {'https://www.archives.cz/web/aktualne/index.php?post_id=938&title=digitAlnI-badatelna%3A-omezeny-provoz', 'https://www.coloradovirtuallibrary.org/accessibility-progress/', 'https://www.coloradovirtuallibrary.org/digital-colorado/colorado-historic-newspapers-collection/', 'https://www.kansalliskirjasto.fi/en/services/digikansalliskirjastofi-digital-service'}
TOKEN = re.compile(r"\[([^\]\n]+)\]\((https?://[^\s)]+)\)|\*\*([^*\n]+)\*\*")
def vetted(url):
    return bool(safe_https(url) and (url in evidence_urls or url in VERIFIED_URLS or urlsplit(url).hostname in VERIFIED_HOSTS))


def inline(text):
    out, pos = [], 0
    for m in TOKEN.finditer(text):
        out.append(esc(text[pos:m.start()]))
        if m.group(3) is not None:
            out.append("<strong>" + inline(m.group(3)) + "</strong>")
        elif vetted(m.group(2)):
            out.append(external(m.group(1), m.group(2)))
        else:
            out.append(esc(m.group(1)))
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out).replace("\n", "<br>")


def plain(text):
    return re.sub(r"\*\*|^#+\s*", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)).strip()


def shorten(text, length=83):
    return text if len(text) <= length else text[:length - 1].rstrip() + "…"


def parse_community(source_text):
    start, end = "<!-- COMMUNITY_WATCH:START -->", "<!-- COMMUNITY_WATCH:END -->"
    assert source_text.count(start) == source_text.count(end) == 1
    block = source_text.split(start)[1].split(end)[0]
    digest_day = day
    stories = []
    for paragraph in re.split(r"\n\s*\n", block.strip()):
        if paragraph.startswith("#"):
            match = re.search(r"\d{4}-\d{2}-\d{2}", paragraph)
            if match:
                digest_day = match.group()
            continue
        m = re.match(r"^\*\*(.*?)\*\*\s*[:：]?\s*", paragraph)
        if m:
            title = m.group(1).rstrip("：:").strip()
            body = paragraph[m.end():]
        else:
            title = shorten(plain(paragraph), 32)
            body = paragraph
        kind = "reddit" if "Reddit" in title or "社区" in title or "热帖" in title else "catalog" if ("新增" in title or "收录" in title) else "official"
        stories.append(dict(title=title, body=body, kind=kind, day=digest_day))
    return stories
stories = parse_community(source)


def nav_url(page, offline):
    routes = {"index": "index.html", "status": "status.html", "catalog": "catalog.html",
              "community": "community.html", "save": "save-anna.html", "about": "about.html"}
    if offline:
        return "#" + ("home" if page == "index" else page)
    return routes[page]


def page_title(num, text, sub, side=""):
    return f'<div class="page-title"><div><div class="eyebrow">{num}</div><h1>{esc(text)}</h1><p>{esc(sub)}</p></div>{f"<small>{esc(side)}</small>" if side else ""}</div>'


def metric(label, val, note):
    return f'<div class="metric"><span class="metric-label">{esc(label)}</span><strong>{esc(str(val))}</strong><small>{esc(note)}</small></div>'


def spotlight(offline, full=False):
    count = f"{snapshot['total']:,}" if snapshot else "—"
    details = ""
    if snapshot:
        keys = [("dead", "死种", "#b75c51"), ("critical", "濒危", "#c28f52"),
                ("endangered", "风险", "#a5aa83"), ("healthy", "健康", "#609679")]
        bar = "".join(f'<span style="width:{(snapshot[k]/snapshot["total"]*100 if snapshot["total"] else 0):.4f}%;background:{color}"></span>' for k, _, color in keys)
        details = '<div class="progressbar" aria-label="第三方聚合状态比例">' + bar + '</div><div class="swarm-counts">' + "".join(f'<div><span>{label}</span> <b>{snapshot[k]:,}</b></div>' for k, label, color in keys) + "</div>"
    note = "第三方聚合统计，不代表文件数或服务恢复。"
    timestamp = f"数据时间：{date_cst(snapshot['scrape_time'])} 北京时间" if snapshot else "暂无可核实的聚合数据。"
    if full:
        action = external("访问 Save Anna 项目 ↗", "https://saveanna.org/", cls="textlink")
    else:
        action = f'<a class="textlink" href="{nav_url("save", offline)}">查看保存进展 →</a>'
    return f'<div class="spotlight"><div class="eyebrow">SAVE ANNA</div><div class="big">{count}</div><p>档案保存看板 · 独立社区</p>{details}<div class="detail"><p>{note}</p><p>{esc(timestamp)}</p></div>{action}</div>'


def home(offline=False):
    catalog_link = nav_url("catalog", offline)
    lines = []
    for i, (key, title, desc) in enumerate(GROUPS, 1):
        link = catalog_link if offline else catalog_link + "?category=" + quote(key)
        attr = f' data-offline-category="{key}"' if offline else ""
        lines.append(f'<a class="category-line" href="{link}"{attr}><span class="num">{i:02}</span><span><b>{title}</b><small>{desc}</small></span><span class="arrow">↗</span></a>')
    history_link = catalog_link if offline else catalog_link + "?category=history-all"
    history_attr = ' data-offline-category="history-all"' if offline else ""
    lines.append(f'<a class="category-line" href="{history_link}"{history_attr}><span class="num">07</span><span><b>历史／社区观察</b><small>{len(legacy)} 项观测记录 · 与公共馆藏区分</small></span><span class="arrow">↗</span></a>')
    take = []
    for kind in ("catalog", "reddit", "official"):
        r = next((s for s in stories if s["kind"] == kind and s not in take), None)
        if r:
            take.append(r)
    take += [s for s in stories if s not in take][:max(0, 3-len(take))]
    news = "".join(f'<a class="news-teaser" href="{nav_url("community", offline)}"><time>{esc(s["day"][5:].replace("-", "."))}</time><h3>{esc(s["title"])}</h3><p>{esc(shorten(plain(s["body"]), 75))}</p></a>' for s in take)
    if not news:
        news = '<p class="note">当前快照未收录社区观察内容。</p>'
    graphic = (DOCS / "assets/knowledge-mark.svg").read_text(encoding="utf-8").replace("<svg ", '<svg class="hero-graphic" ', 1)
    metrics = "".join([
        metric("全部监测项", nall, f"{len(public)} 公共资源 + {len(legacy)} 历史记录"),
        metric("公共资源网页可达", counts["🟢"], f"{counts['🟡']} 待确认 · {counts['🔴']} 异常 · {counts['⚪']} 未测"),
        metric("今日新收录来源", f"+{added_count}", "新收录不代表新发布"),
        metric("Save Anna", f"{snapshot['total']:,}" if snapshot else "—", "第三方聚合统计"),
    ])
    return f'''<section id="home" class="hero"><div><div class="eyebrow">OPEN KNOWLEDGE / 全球开放知识库观察</div><h1>after-anna</h1><h2>人永远有检索知识的需求。</h2><div class="project-entry">{external("GitHub 开源项目 ↗","https://github.com/zeyuShawn/after-anna",cls="project-link",title="查看 after-anna 项目源码与更新记录")}</div><p>追踪全球开放共享的知识库、公共数字馆藏与学术资源。<br>持续记录可用性、开放条件和可靠性。</p><div class="actions"><a class="button" href="{catalog_link}">浏览资源目录 →</a><a class="textlink" href="{nav_url("status",offline)}">查看来源监测 →</a></div></div>{graphic}</section>
<div class="metrics">{metrics}</div><p class="metric-time">最近一次实测：{esc(stamp)} 北京时间 · 每日更新</p>
<div class="home-columns"><section><div class="section-header"><h2><span class="sectnum">01</span>资源目录</h2><a href="{catalog_link}">浏览全部 →</a></div>{''.join(lines)}</section>
<section><div class="section-header"><h2><span class="sectnum">02</span>最新动态</h2><a href="{nav_url("community",offline)}">全部动态 →</a></div>{news}<p class="note">Reddit / 官方馆藏 / 新收录资源</p></section>
<section><div class="section-header"><h2><span class="sectnum">03</span>保护专题</h2></div>{spotlight(offline)}</section></div>'''


def options(items):
    return "".join(f'<option value="{esc(str(key),quote=True)}">{esc(str(label))}</option>' for key, label in items)


def status_page(offline=False):
    rows = []
    for i, r in enumerate(public + legacy):
        kind = r["kind"]
        category = r.get("group", "history")
        name = r["name"]
        anchor = r.get("anchor", "public-" + str(i))
        if kind == "public":
            name_html = external(name + " ↗", r["url"])
            desc = r.get("tag", "")
        elif r.get("external"):
            name_html = external(name + " ↗", r["url"], title="原有观测页面；非馆藏授权或可用性保证")
            desc = r["tag"] + (" · 社区观察" if kind == "community" else " · 历史观察")
        else:
            detail = "#catalog-" + anchor if offline else "catalog.html#catalog-" + anchor
            name_html = f'<a href="{detail}" title="查看该历史观测的目录记录">{esc(name)} →</a>'
            desc = r["tag"] + " · 历史观察"
        cls, label = ICON_DATA[r["icon"]]
        if kind == "public":
            actual = esc(r["result"]) + f'<small>{esc(date_cst(r["checked_at"]))} 北京时间</small>'
        else:
            actual = esc(r["observed"]) + f'<small>{esc(date_cst(r["checked_at"]))} 北京时间</small>'
            if r.get("manual_report") and r.get("manual_date"):
                actual += f'<div class="manual-evidence">{esc(r["manual_report"])}<small>{esc(r["manual_date"])}</small></div>'
        query = esc(" ".join([name, desc, r["purpose"], r["result"]]).lower(), quote=True)
        rows.append(f'<tr id="{anchor}" data-kind="{kind}" data-category="{category}" data-status="{cls}" data-name="{esc(name,quote=True)}" data-order="{i}" data-query="{query}"><td>{name_html}<small>{esc(desc)}</small></td><td>{state_html(r["icon"])}</td><td>{esc(r["reachability"])}</td><td>{esc(r["method"])}</td><td>{actual}</td><td>{esc(r["purpose"])}</td></tr>')
    summary = f'<div class="summary"><div><label>全部监测项</label><b>{nall}</b><small>公共资源与历史／社区记录</small></div><div><label>公共资源</label><b>{len(public)}</b><small>目录收录</small></div><div><label>原有观测记录</label><b>{len(legacy)}</b><small>状态与目录均可查阅</small></div><div><label>公共资源网页可达</label><b class="green">{counts["🟢"]} / {len(public)}</b><small>{counts["🟡"]} 待确认 · {counts["🔴"]} 异常 · {counts["⚪"]} 未测</small></div></div>'
    copt = options([(k,v) for k,v,_ in GROUPS]+[("monitoring","档案服务与保存监测"),("community","社区讨论")])
    return f'''<section class="page" id="status">{page_title("02 / SERVICE STATUS","来源状态监测","所有来源使用同一张状态表，包含原有历史与社区记录。逐个验证正常入口能否打开；功能检索与下载并不等同于网页可达。",stamp+" 北京时间")}{summary}
<div class="controls"><input id="status-q" type="search" placeholder="搜索来源名称、用途或状态" aria-label="搜索来源"><select id="status-kind" aria-label="来源类型"><option value="">全部来源 {nall}</option><option value="public">公共资源 {len(public)}</option><option value="history">历史／社区 {len(legacy)}</option></select><select id="status-category" aria-label="资源分类"><option value="">全部分类</option>{copt}</select><select id="status-filter" aria-label="访问状态"><option value="">全部状态</option>{options(ICON_DATA.values())}</select><select id="status-sort" aria-label="排序"><option value="">默认顺序</option><option value="name">按名称</option><option value="state">按状态</option></select><span id="status-shown" class="shown" role="status">{nall} 项监测记录</span></div>
<div class="table-wrap" tabindex="0"><table><thead><tr><th scope="col">来源</th><th scope="col">访问状态</th><th scope="col">网页连通性</th><th scope="col">检测方式</th><th scope="col">实测状态</th><th scope="col">用途</th></tr></thead><tbody id="status-rows">{''.join(rows)}</tbody></table></div><p class="empty" id="status-empty" hidden>无符合条件的监测记录。</p>
<div class="legend">{state_html("🟢","正常网页可达")}{state_html("🟡","受限或待确认")}{state_html("🔴","停服公告或多次失败")}{state_html("⚪","未检测")}</div><p class="note">来源名称打开原有观测页面或数据接口；历史记录并非合法开放馆藏或服务可用性的确认。自动探测及注明的浏览器复核仅代表各自网络（地区未核实）；人工反馈仅代表报告时间及网络。绿标仅确认正常入口可达，不保证检索、登录、下载、其他内容或地区。公告页不代表原服务恢复。</p></section>'''


def catalog_page(offline=False):
    cards = []
    for r in public:
        query = esc(" ".join([r["name"],r["category"],r["tag"],r["purpose"],r["format"],r["fee"]]).lower(),quote=True)
        cls, _ = ICON_DATA[r["icon"]]
        policy = external("官方访问说明 ↗", r["evidence"]) if r["evidence"] and safe_https(r["evidence"]) else '<span>按机构访问条件使用</span>'
        paid = " paid" if "付费" in r["fee"] or "订阅" in r["fee"] else ""
        cards.append(f'<article class="source" data-kind="public" data-query="{query}" data-status="{cls}" data-category="{r["group"]}" data-fee="{esc(r["fee"],quote=True)}" data-format="{esc((r["format"]+" "+r["purpose"]).lower(),quote=True)}"><div class="source-head"><span>{esc(r["tag"])}</span>{state_html(r["icon"])}</div><h3>{external(r["name"],r["url"])}</h3><p>{esc(r["format"])}</p><small class="history-checked">{esc(r["method"])} · {esc(r["result"])}</small><span class="fee-tag{paid}">{esc(r["fee"])}</span><div class="card-bottom">{policy}{external("访问馆藏 →",r["url"])}</div></article>')
    cards.append(f'<div class="catalog-observation-heading" id="historical-observations"><div class="eyebrow">HISTORICAL / COMMUNITY OBSERVATION</div><h2>历史／社区观察 <small>{len(legacy)} 项</small></h2><p>以下为原有监测对象，与已核实的公共馆藏分开标识；页面响应不代表全文可用或取得授权。</p></div>')
    for r in legacy:
        group = HISTORY_GROUP_MAP.get(r["group"], "history-monitoring")
        tag = r["tag"]
        cls, _ = ICON_DATA[r["icon"]]
        anchor = "catalog-" + r["anchor"]
        status_link = "#" + r["anchor"] if offline else "status.html#" + r["anchor"]
        detail = f'<a href="{status_link}">查看实测记录 →</a>'
        title = external(r["name"], r["url"], title="原有监测页面；馆藏授权未核实") if r.get("external") else esc(r["name"])
        action = external("打开观测页面 ↗", r["url"]) if r.get("external") else ""
        query = esc(" ".join([r["name"],tag,r["purpose"],"历史 社区 观察",r["observed"]]).lower(),quote=True)
        checked = esc(date_cst(r["checked_at"]))
        manual = f'<small class="history-manual">{esc(r["manual_report"])} · {esc(r["manual_date"])}</small>' if r.get("manual_report") else ""
        cards.append(f'<article class="source historical-source" id="{anchor}" data-kind="history" data-query="{query}" data-status="{cls}" data-category="{group}" data-fee="未核实" data-format=""><div class="source-head"><span>{esc(tag)} · 历史／社区</span>{state_html(r["icon"])}</div><h3>{title}</h3><p>{esc(r["purpose"])}</p><small class="history-checked">{esc(r["observed"])} · {checked} 北京时间</small>{manual}<span class="fee-tag">访问条件与授权未核实</span><div class="card-bottom">{detail}{action}</div></article>')
    side = [f'<button data-category-button="" aria-pressed="true">全部记录 <small>{nall}</small></button>']
    for key,label,desc in GROUPS:
        side.append(f'<button data-category-button="{key}" aria-pressed="false">{label} <small>{sum(r["group"]==key for r in public)}</small></button>')
    side.append(f'<button data-category-button="history-all" aria-pressed="false">历史／社区观察 <small>{len(legacy)}</small></button>')
    for key, label in HISTORY_GROUPS:
        side.append(f'<button class="historical-category" data-category-button="{key}" aria-pressed="false">{label} <small>{sum(HISTORY_GROUP_MAP.get(r["group"])==key for r in legacy)}</small></button>')
    categories = [(g,l) for g,l,_ in GROUPS] + [("history-all","全部历史／社区观察")] + list(HISTORY_GROUPS)
    return f'''<section class="page" id="catalog">{page_title("03 / RESOURCE CATALOG","全球开放资源目录","按资料类型、费用与文件格式查找开放馆藏，并查阅独立标识的历史／社区观察。",f"{len(public)} 个公共来源 · {len(legacy)} 项历史／社区观察")}
<div class="catalog-layout"><aside class="categories" aria-label="资源分类"><h3>分类索引</h3>{''.join(side)}</aside><div class="catalog-body"><div class="controls"><input id="q" type="search" placeholder="搜索来源名称、档案类型或文件格式" aria-label="搜索档案"><select id="category" aria-label="资源分类"><option value="">全部分类</option>{options(categories)}</select><select id="fee" aria-label="访问条件"><option value="">全部费用</option><option value="免费">含免费资源</option><option value="paid">含付费或订阅</option><option value="订阅">含订阅</option><option value="借阅">授权借阅</option><option value="未核实">访问条件未核实</option></select><select id="format" aria-label="文件与资料类型"><option value="">全部格式</option><option value="pdf">PDF</option><option value="jpg">JPG</option><option value="png">PNG</option><option value="ocr">OCR</option><option value="图像">图像</option><option value="数据">数据</option><option value="地图">地图</option><option value="音">影音</option></select><select id="filter" aria-label="资源状态"><option value="">全部状态</option>{options(ICON_DATA.values())}</select><span id="shown" class="shown" role="status">{nall} 项目录记录</span></div><div class="catalog-grid" id="sources">{''.join(cards)}</div><p id="empty" hidden class="empty">没有匹配的记录，尝试其他关键词。</p><p class="note">公共资源费用标签描述访问路径；历史／社区观察不属于已核实的开放馆藏，不提供下载或镜像推荐。免费下载不代表无限制再利用。是否可下载与再传播，以具体馆藏和机构正式授权为准。</p></div></div></section>'''


def community_page(offline=False):
    labels={"catalog":"新收录", "reddit":"社区观察", "official":"官方／档案动态"}
    items = "".join(f'<article class="story" data-kind="{s["kind"]}"><small>{esc(labels[s["kind"]])} · 观察日期 {esc(s["day"])}</small><h3>{esc(s["title"])}</h3><p>{inline(s["body"])}</p></article>' for s in stories)
    portal = "".join(f'<a class="community-link" href="{esc(url,quote=True)}" target="_blank" rel="noopener noreferrer"><b>{esc(name)}</b><span>↗</span></a>' for name,url in COMMUNITIES.items())
    return f'''<section class="page" id="community">{page_title("04 / COMMUNITY WATCH","全球知识库动态与社区观察","区分已核实的官方消息、资源新增与公开社区讨论。监测范围和索引滞后会在观察中注明。")}
<div class="community-layout"><div><div class="tabs" aria-label="动态分类"><button data-story-filter="" aria-pressed="true">全部动态</button><button data-story-filter="official" aria-pressed="false">官方馆藏</button><button data-story-filter="reddit" aria-pressed="false">Reddit 社区</button><button data-story-filter="catalog" aria-pressed="false">新收录资源</button></div><div class="community-list">{items or '<p class="note">当前快照未收录社区内容。</p>'}</div><p class="note">讨论仅作为发现线索；网页内保留已核实的机构证据链接。{external("完整社区观察与历史记录 ↗","https://github.com/zeyuShawn/after-anna/blob/main/docs/community-watch.md")}</p></div>
<aside>{spotlight(offline)}<div class="aside-box"><h3>持续观察社区</h3>{portal}<p class="note">跟踪公开讨论；未经核实的传闻不视为事实。</p></div></aside></div></section>'''


def save_page():
    return f'''<section class="page" id="save">{page_title("05 / PROTECTION SPOTLIGHT","Save Anna · 保护专题","记录独立社区档案保存项目的聚合统计及页面状态。")}<div class="save-hero">{spotlight(False,full=True)}<div class="save-info"><div class="eyebrow">独立社区项目</div><h3>Save Anna · 档案保存看板</h3><p>{state_html(service_icon(save))} {esc(STATE_LABELS.get(save["state"],save["state"]))} · {esc(date_cst(save["checked_at"]))} 北京时间</p><p>项目发布的聚合种群统计供保护进展观察，不能被解释为文件数、可下载量或原服务恢复的公告；当更新未能核实时，仍显示上一快照真实时间。</p><p>{external("了解 Save Anna 项目 ↗","https://saveanna.org/")}</p></div></div></section>'''


def about_page(offline=False):
    offline_link = '本文件已包含完整离线阅读内容。' if offline else '<a href="offline.html" download>下载独立离线阅读版 ↓</a>'
    return f'''<section class="page" id="about">{page_title("06 / ABOUT","关于 after-anna","人永远有检索知识的需求。知识不应依赖任何一个平台的存续。")}<div class="about-grid"><article id="method"><div class="eyebrow">01 / METHOD</div><h3>监测口径</h3><p>公开资源来自机构官方馆藏与有明确合法使用路径的服务。正常入口可达即标绿；HTML 无法确认时可用当次浏览器可见页面复核；只有标题、空白、登录验证或访问受限不标绿；停服公告或多次探测失败标红；功能样例单独列示，不作为绿标的必要条件。</p><p>各地网络可能不同；开放检索不意味着全部全文均可免费下载。</p></article><article id="example"><div class="eyebrow">02 / EVIDENCE</div><h3>如何核对馆藏：以《海国图志》为例</h3><p>魏源 · 中国近代史文献。先核对著者、刊刻时间、卷数、序跋与实际数字化范围。</p><p>LOC/WDL 相关记录包含卷一影像及百卷目录，不能据此断言整个百卷藏本均有完整电子影像。</p>{external("美国国会图书馆公开馆藏记录 ↗","https://www.loc.gov/item/2021666430/")}</article><article><div class="eyebrow">03 / OFFLINE</div><h3>独立阅读与可用性</h3><p>所有页面采用本地内嵌样式、静态快照和筛选逻辑，不依赖 GitHub 登录、海外 CDN 或第三方脚本。外部来源仍有各自网络和访问条件。</p>{offline_link}</article><article><div class="eyebrow">04 / PROJECT</div><h3>项目与贡献</h3><p>本项目不代表任何图书馆、平台或社区的官方立场，不托管第三方内容。欢迎反馈来源状态、官方馆藏及证据。</p>{external("GitHub 项目 ↗","https://github.com/zeyuShawn/after-anna")} · {external("反馈问题 ↗","https://github.com/zeyuShawn/after-anna/issues")}</article></div></section>'''


def render(page, body, offline=False):
    labels = [("index","首页"),("status","状态监测"),("catalog","资源目录"),("community","社区动态"),("save","Save Anna"),("about","关于")]
    nav = "".join(f'<a href="{nav_url(k,offline)}"{ " aria-current="+chr(34)+"page"+chr(34) if page==k else ""}>{v}</a>' for k,v in labels)
    title = dict(labels).get(page,"离线阅读")
    markup = (ROOT / "template.html").read_text(encoding="utf-8")
    for key, val in {
        "TITLE": esc(title), "CSS": (ROOT/"editorial.css").read_text(encoding="utf-8"),
        "SCRIPT": (ROOT/"filters.js").read_text(encoding="utf-8"), "PAGE": page,
        "HOME": nav_url("index",offline), "NAV": nav, "BODY": body,
        "ABOUT": nav_url("about",offline), "OFFLINE": "#about" if offline else "offline.html",
        "STAMP": esc(stamp + " 北京时间 · " + ref),
    }.items():
        markup = markup.replace("@@"+key+"@@", val)
    assert not re.search(r"@@[A-Z]+@@",markup)
    return markup

pages = {"index":home(), "status":status_page(), "catalog":catalog_page(),
         "community":community_page(), "save-anna":save_page(), "about":about_page()}
for filename, body in pages.items():
    (DOCS / (filename+".html")).write_text(render("save" if filename=="save-anna" else filename,body),encoding="utf-8")
offline = home(True) + "\n".join('<div class="offline-only">'+body+'</div>' for body in [status_page(True),catalog_page(True),community_page(True),save_page(),about_page(True)])
(DOCS/"offline.html").write_text(render("offline",offline,offline=True),encoding="utf-8")
edition_path.write_text(json.dumps(edition,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"public":len(public),"legacy":len(legacy),"rows":nall,"counts":counts,"stamp":stamp,"new":added_count,"pages":list(pages)+["offline"]},ensure_ascii=False))

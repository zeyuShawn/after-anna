"""Sites listed in the project references and in the status snapshot."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Site:
    name: str
    url: str
    role: str
    adapter: str = ""
    sample: str = "The Federalist Papers"


SITES = (
    Site('Project Gutenberg', 'https://www.gutenberg.org/', '公版与开放电子书', 'gutenberg', 'The Federalist Papers'),
    Site('LibriVox', 'https://librivox.org/', '公版有声书', 'librivox', 'Frankenstein'),
    Site('Standard Ebooks', 'https://standardebooks.org/ebooks', '公版电子书', 'standard', 'Frankenstein'),
    Site('Internet Archive', 'https://archive.org/', '数字馆藏与借阅', 'internet_archive', 'The Federalist Papers'),
    Site('Open Library', 'https://openlibrary.org/', '书目、部分阅读与借阅', 'open_library', 'The Federalist Papers'),
    Site('Wikisource', 'https://wikisource.org/', '开放文本'),
    Site('Wikimedia Commons', 'https://commons.wikimedia.org/', '开放许可与公版数字资源'),
    Site('HathiTrust', 'https://www.hathitrust.org/', '数字馆藏，访问按权限'),
    Site('Library of Congress', 'https://www.loc.gov/collections/', '公共馆藏及数字档案'),
    Site('Digital Public Library of America', 'https://dp.la/', '公共馆藏联合发现'),
    Site('Europeana', 'https://www.europeana.eu/en', '公共馆藏联合发现'),
    Site('Gallica / BnF', 'https://gallica.bnf.fr/', '公共馆藏及数字档案'),
    Site('British Library', 'https://www.bl.uk/', '公共馆藏及数字档案'),
    Site('Japan National Diet Library', 'https://www.ndl.go.jp/en/', '公共馆藏及数字档案'),
    Site('中国国家图书馆', 'https://www.nlc.cn/', '公共馆藏及数字档案'),
    Site('国家哲学社会科学文献中心', 'https://www.ncpssd.cn/', '学术文献，部分需注册'),
    Site('National Library of Australia · Trove', 'https://trove.nla.gov.au/', '公共馆藏联合发现'),
    Site('arXiv', 'https://arxiv.org/', '开放科研预印本'),
    Site('PubMed Central', 'https://pmc.ncbi.nlm.nih.gov/', '科研全文，许可因文章而异'),
    Site('DOAJ', 'https://doaj.org/', '开放获取期刊目录'),
    Site('Zenodo', 'https://zenodo.org/', '科研数据与成果，访问按记录'),
    Site('OpenAlex', 'https://openalex.org/', '开放学术元数据'),
    Site('Crossref', 'https://www.crossref.org/', '学术元数据与 DOI'),
    Site('World Bank Open Data', 'https://data.worldbank.org/', '开放发展数据'),
    Site('UN Data', 'https://data.un.org/', '开放统计数据'),
    Site('Libby', 'https://libbyapp.com/', '凭参与图书馆的借阅证查询'),
    Site('BorrowBox', 'https://www.borrowbox.com/', '凭参与图书馆的借阅证查询'),
)


STATE_LABELS = {
    "matched": "样例查询成功",
    "sample": "公开样例内容验证成功",
    "empty": "搜索响应正常，样例未命中",
    "page": "页面可达",
    "protected": "访问受限或要求验证",
    "notice": "返回公告页",
    "limited": "请求受限",
    "redirected": "跨域跳转",
    "timeout": "超时",
    "tls": "TLS 证书验证失败",
    "data": "数据接口可用",
    "failed": "连接失败或上游错误",
    "not_found": "入口不存在",
    "unexpected": "响应无法识别",
    "skipped": "缺少作品线索",
}


ENGLISH_STATE_LABELS = {
    "matched": "Sample search succeeded",
    "sample": "Public sample content verified",
    "empty": "Search responded with no sample match",
    "page": "Page reachable",
    "protected": "Access restricted or verification required",
    "notice": "Notice page returned",
    "limited": "Rate limited",
    "redirected": "Redirected to another domain",
    "timeout": "Timed out",
    "tls": "TLS certificate verification failed",
    "data": "Data endpoint reachable",
    "failed": "Connection failed or upstream error",
    "not_found": "Endpoint not found",
    "unexpected": "Unrecognized response",
    "skipped": "No title evidence",
}


ENGLISH_SITE_NAMES = {
    "中国国家图书馆": "National Library of China",
    "国家哲学社会科学文献中心": "National Center for Philosophy and Social Sciences Documentation",
}


ENGLISH_SITE_ROLES = {
    '公版与开放电子书': 'Public-domain and open ebooks',
    '公版有声书': 'Public-domain audiobooks',
    '公版电子书': 'Public-domain ebooks',
    '开放文本': 'Open texts',
    '开放许可与公版数字资源': 'Openly licensed and public-domain digital resources',
    '数字馆藏，访问按权限': 'Digital collections, access varies',
    '公共馆藏及数字档案': 'Public collections and digital archives',
    '公共馆藏联合发现': 'Federated public collection discovery',
    '学术文献，部分需注册': 'Scholarly resources, registration may be required',
    '开放科研预印本': 'Open research preprints',
    '科研全文，许可因文章而异': 'Research full text, licenses vary',
    '开放获取期刊目录': 'Open-access journal directory',
    '科研数据与成果，访问按记录': 'Research outputs and datasets, access varies',
    '开放学术元数据': 'Open scholarly metadata',
    '学术元数据与 DOI': 'Scholarly metadata and DOIs',
    '开放发展数据': 'Open development data',
    '开放统计数据': 'Open statistics',
    "数字馆藏与借阅": "Digital holdings and lending",
    "书目、部分阅读与借阅": "Catalog records, reading and lending where available",
    "凭参与图书馆的借阅证查询": "Search and borrowing through participating libraries",
    "社区讨论": "Community discussion",
}

# Verified public collections, separate from historical service observations.
import json
from pathlib import Path
ARCHIVES = json.loads((Path(__file__).resolve().parent / "docs/archive-catalog.json").read_text(encoding="utf-8"))
SITES += tuple(Site(a["name"], a["url"], a["category"] + " · " + a["fee"] + " · " + a["format"]) for a in ARCHIVES)
ENGLISH_SITE_ROLES.update({a["category"] + " · " + a["fee"] + " · " + a["format"]: a["category_en"] + " · " + a["fee_en"] + " · " + a["format_en"] for a in ARCHIVES})

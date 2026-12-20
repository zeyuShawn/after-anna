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
    Site("LibGen — .bz", "https://libgen.bz/", "书目记录", "libgen"),
    Site("LibGen — .vg", "https://libgen.vg/", "书目记录", "libgen"),
    Site("Z-Library", "https://z-library.sk/", "站内搜索，可能要求登录或验证"),
    Site("WeLib", "https://welib.gl/", "站内搜索，可能要求验证"),
    Site("My Anonamouse", "https://www.myanonamouse.net/", "会员入口"),
    Site("Anna’s Archive", "https://annas-archive.gl/", "原服务域名"),
    Site("Anna’s Archive — .pk", "https://annas-archive.pk/", "原服务域名"),
    Site("Anna’s Archive — .gd", "https://annas-archive.gd/", "原服务域名"),
    Site("Anna’s Archive Mirror Index", "https://annas-archive.info/", "截图中的第三方监测目录"),
    Site("Open SLUM", "https://open-slum.org/", "第三方镜像监测"),
    Site("Open SLUM 2.0", "https://open-slum.pages.dev/", "第三方镜像监测"),
    Site("Libmirror", "https://libmirror.com/", "第三方镜像监测"),
    Site("Libby", "https://libbyapp.com/", "凭参与图书馆的借阅证查询"),
    Site("BorrowBox", "https://www.borrowbox.com/", "凭参与图书馆的借阅证查询"),
    Site("Project Gutenberg", "https://www.gutenberg.org/", "开放电子书", "gutenberg"),
    Site("LibriVox", "https://librivox.org/", "有声书，兼用 Internet Archive 的 LibriVox 馆藏", "librivox", "Frankenstein"),
    Site("Standard Ebooks", "https://standardebooks.org/ebooks", "开放电子书", "standard", "Frankenstein"),
    Site("Internet Archive", "https://archive.org/", "数字馆藏与借阅", "internet_archive"),
    Site("Open Library", "https://openlibrary.org/", "书目、部分阅读与借阅", "open_library"),
    Site("bence 做种观测", "https://aa.bence.gay/", "种子群观测与清单"),
    Site("bence 历史数据", "https://aa.bence.gay/api/history?range=24h", "种子群历史统计", "swarm"),
    Site("ATor", "https://project-elyx.github.io/ATor/", "按空间筛选种子及种子群观测"),
    Site("r/trackers", "https://www.reddit.com/r/trackers/", "社区讨论"),
    Site("r/Piracy", "https://www.reddit.com/r/Piracy/", "社区讨论"),
    Site("r/Annas_Archive", "https://www.reddit.com/r/Annas_Archive/", "社区讨论"),
)


STATE_LABELS = {
    "matched": "样例查询成功",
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
    "bence 做种观测": "bence swarm dashboard",
    "bence 历史数据": "bence swarm history",
}


ENGLISH_SITE_ROLES = {
    "书目记录": "Bibliographic records",
    "站内搜索，可能要求登录或验证": "Site search may require login or verification",
    "站内搜索，可能要求验证": "Site search may require verification",
    "会员入口": "Membership portal",
    "原服务域名": "Original service domain",
    "截图中的第三方监测目录": "Third-party status index mentioned in the reference",
    "第三方镜像监测": "Third-party mirror monitor",
    "凭参与图书馆的借阅证查询": "Search and borrowing through participating libraries",
    "开放电子书": "Open ebooks",
    "有声书，兼用 Internet Archive 的 LibriVox 馆藏": "Audiobooks, with the Internet Archive LibriVox collection as a fallback",
    "数字馆藏与借阅": "Digital holdings and lending",
    "书目、部分阅读与借阅": "Catalog records, reading and lending where available",
    "种子群观测与清单": "Swarm monitoring and torrent catalog",
    "种子群历史统计": "Historical swarm data",
    "按空间筛选种子及种子群观测": "Torrent selection by available storage and swarm monitoring",
    "社区讨论": "Community discussion",
}

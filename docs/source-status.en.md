# Source status

[Back to README](../README.en.md) · [简体中文](source-status.md)

This is a snapshot from the network running the probe, not a guarantee of access from another network. A sample search, page response, and data API check measure different things.

<!-- SOURCE_STATUS:START -->

Last checked 2026-12-19 15:20:17 UTC from the network running the probe.

| Source | Check | Observed status | Purpose |
| --- | --- | --- | --- |
| [LibGen — .bz](https://libgen.bz/) | Sample search | Sample search succeeded (8 records) | Bibliographic records |
| [LibGen — .vg](https://libgen.vg/) | Sample search | Sample search succeeded (8 records) | Bibliographic records |
| [Z-Library](https://z-library.sk/) | Page response | Connection failed or upstream error | Site search may require login or verification |
| [WeLib](https://welib.gl/) | Page response | Page reachable | Site search may require verification |
| [My Anonamouse](https://www.myanonamouse.net/) | Page response | Page reachable | Membership portal |
| [Anna’s Archive](https://annas-archive.gl/) | Page response | Notice page returned | Original service domain |
| [Anna’s Archive — .pk](https://annas-archive.pk/) | Page response | Notice page returned | Original service domain |
| [Anna’s Archive — .gd](https://annas-archive.gd/) | Page response | Notice page returned | Original service domain |
| [Anna’s Archive Mirror Index](https://annas-archive.info/) | Page response | Page reachable | Third-party status index mentioned in the reference |
| [Open SLUM](https://open-slum.org/) | Page response | Page reachable | Third-party mirror monitor |
| [Open SLUM 2.0](https://open-slum.pages.dev/) | Page response | Unrecognized response | Third-party mirror monitor |
| [Libmirror](https://libmirror.com/) | Page response | Page reachable | Third-party mirror monitor |
| [Libby](https://libbyapp.com/) | Page response | Page reachable | Search and borrowing through participating libraries |
| [BorrowBox](https://www.borrowbox.com/) | Page response | Page reachable | Search and borrowing through participating libraries |
| [Project Gutenberg](https://www.gutenberg.org/) | Sample search (gutendex.com) | Sample search succeeded (3 records) | Open ebooks |
| [LibriVox](https://librivox.org/) | Sample search (archive.org · LibriVox collection) | Sample search succeeded (8 records) | Audiobooks, with the Internet Archive LibriVox collection as a fallback |
| [Standard Ebooks](https://standardebooks.org/ebooks) | Sample search | Sample search succeeded (1 record) | Open ebooks |
| [Internet Archive](https://archive.org/) | Sample search | Sample search succeeded (8 records) | Digital holdings and lending |
| [Open Library](https://openlibrary.org/) | Sample search | Sample search succeeded (8 records) | Catalog records, reading and lending where available |
| [bence swarm dashboard](https://aa.bence.gay/) | Page response | Redirected to another domain | Swarm monitoring and torrent catalog |
| [bence swarm history](https://aa.bence.gay/api/history?range=24h) | Data API | Data endpoint reachable (96 points) | Historical swarm data |
| [ATor](https://project-elyx.github.io/ATor/) | Page response | Page reachable | Torrent selection by available storage and swarm monitoring |
| [r/trackers](https://www.reddit.com/r/trackers/) | Page response | Page reachable | Community discussion |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | Page response | Page reachable | Community discussion |

<!-- SOURCE_STATUS:END -->

Use the local app to check from your network. Maintainers can run `python probe.py --refresh-readme` to refresh both language versions and README summaries together.

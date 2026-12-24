# Source status

[Back to README](../README.en.md) · [简体中文](source-status.md)

This is a snapshot from the network running the probe, not a guarantee of access from another network. A sample search, page response, and data API check measure different things.

<!-- SOURCE_STATUS:START -->

Last checked 2026-12-24 23:10:12 UTC from the network running the probe.

🟢 Endpoint responded · 🔴 Endpoint check failed · 🟡 Inconclusive. A notice page is a response, not proof the service works.

| Source | Connectivity | Check | Observed status | Purpose |
| --- | --- | --- | --- | --- |
| [LibGen — .bz](https://libgen.bz/) | 🟢 Responded | Sample search | Sample search succeeded (8 records) | Bibliographic records |
| [LibGen — .vg](https://libgen.vg/) | 🟢 Responded | Sample search | Sample search succeeded (8 records) | Bibliographic records |
| [Z-Library](https://z-library.sk/) | 🔴 Failed | Page response | Connection failed or upstream error | Site search may require login or verification |
| [WeLib](https://welib.gl/) | 🟢 Responded | Page response | Page reachable | Site search may require verification |
| [My Anonamouse](https://www.myanonamouse.net/) | 🟡 Inconclusive | Page response | Access restricted or verification required | Membership portal |
| [Anna’s Archive](https://annas-archive.gl/) | 🟢 Responded | Page response | Notice page returned | Original service domain |
| [Anna’s Archive — .pk](https://annas-archive.pk/) | 🟢 Responded | Page response | Notice page returned | Original service domain |
| [Anna’s Archive — .gd](https://annas-archive.gd/) | 🟢 Responded | Page response | Notice page returned | Original service domain |
| [Anna’s Archive Mirror Index](https://annas-archive.info/) | 🟡 Inconclusive | Page response | Access restricted or verification required | Third-party status index mentioned in the reference |
| [Open SLUM](https://open-slum.org/) | 🟢 Responded | Page response | Page reachable | Third-party mirror monitor |
| [Open SLUM 2.0](https://open-slum.pages.dev/) | 🟡 Inconclusive | Page response | Unrecognized response | Third-party mirror monitor |
| [Libmirror](https://libmirror.com/) | 🟢 Responded | Page response | Page reachable | Third-party mirror monitor |
| [Libby](https://libbyapp.com/) | 🟢 Responded | Page response | Page reachable | Search and borrowing through participating libraries |
| [BorrowBox](https://www.borrowbox.com/) | 🟢 Responded | Page response | Page reachable | Search and borrowing through participating libraries |
| [Project Gutenberg](https://www.gutenberg.org/) | 🟢 Responded | Sample search | Sample search succeeded (3 records) | Open ebooks |
| [LibriVox](https://librivox.org/) | 🟢 Responded | Sample search (archive.org · LibriVox collection) | Sample search succeeded (8 records) | Audiobooks, with the Internet Archive LibriVox collection as a fallback |
| [Standard Ebooks](https://standardebooks.org/ebooks) | 🟢 Responded | Sample search | Sample search succeeded (1 record) | Open ebooks |
| [Internet Archive](https://archive.org/) | 🟢 Responded | Sample search | Sample search succeeded (8 records) | Digital holdings and lending |
| [Open Library](https://openlibrary.org/) | 🟢 Responded | Sample search | Sample search succeeded (8 records) | Catalog records, reading and lending where available |
| [bence swarm dashboard](https://aa.bence.gay/) | 🟡 Inconclusive | Page response | Redirected to another domain | Swarm monitoring and torrent catalog |
| [bence swarm history](https://aa.bence.gay/api/history?range=24h) | 🟢 Responded | Data API | Data endpoint reachable (96 points) | Historical swarm data |
| [ATor](https://project-elyx.github.io/ATor/) | 🟢 Responded | Page response | Page reachable | Torrent selection by available storage and swarm monitoring |
| [r/trackers](https://www.reddit.com/r/trackers/) | 🟢 Responded | Page response | Page reachable | Community discussion |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | 🟢 Responded | Page response | Page reachable | Community discussion |
| [r/Annas_Archive](https://www.reddit.com/r/Annas_Archive/) | 🟢 Responded | Page response | Page reachable | Community discussion |

<!-- SOURCE_STATUS:END -->

**Manual observation (historical report, not the current probe):** On 2026-12-23 at 18:28 Beijing time, a report indicated successful Z-Library sign-in from a particular network. Post-login service functionality was not independently verified; the dots above still reflect only the current automated checks.

Use the local app to check from your network. Maintainers can run `python probe.py --refresh-readme` to refresh both language versions with the same tables in both READMEs.

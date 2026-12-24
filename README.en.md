<h1 align="center">
  <img src="docs/assets/hero-en.png" width="880" alt="Anna’s Rebirth · Preserve Anna’s Archive. Find the right edition.">
</h1>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

Anna’s Rebirth helps volunteers preserve digital archives and readers verify book editions and holdings across multiple catalogs.

## Get started

- **[Help preserve digital archives](docs/anna-archive-seeding.md)**: Read the preservation guide (in Chinese), choose a task that fits your available storage, or report a source for review.
- **[Find a book and verify its edition](#search-books-and-mirrors)**: Search by title or ISBN in the local tool and compare catalog records. To see how it works first, read the [Maritime Kingdoms edition example](#edition-example-the-maritime-kingdoms).

**Daily monitoring:** [Source status monitoring](#source-status-monitoring) reports measured reachability, sample searches, and data API checks. The [Reddit digest](#reddit-digest) highlights relevant threads and comments from three communities. Community reports are kept separate from measured results. The [Save Anna spotlight](#save-anna--preservation-status) presents a separate snapshot of that project’s dashboard.

## Reddit digest

<!-- COMMUNITY_WATCH:START -->

### Daily watch · 2026-12-25 (Beijing time)

| Community | Posts and noteworthy comments | Assessment |
| --- | --- | --- |
| [r/Annas_Archive](https://www.reddit.com/r/Annas_Archive/) | The current hot listing surfaced an [impersonation warning](https://www.reddit.com/r/Annas_Archive/comments/1ys5vqc/warning_someone_is_repeatedly_replacing_annass/) (displayed as roughly one day old when retrieved). The post alleges that external encyclopedia links were replaced; a [recent comment](https://www.reddit.com/r/Annas_Archive/comments/1ys5vqc/comment/19um0ac5ntxlw/) reports registering on a questionable site. | Community security lead, not an independent assessment. Be cautious of impersonation pages requesting sign-in or payment; reachability and claims of official status do not establish authenticity. All three original domains returned notice pages in this run; no verifiable announcement of restored original service surfaced. |
| [r/Piracy](https://www.reddit.com/r/Piracy/) | A [discussion around December 23](https://www.reddit.com/r/Piracy/comments/1yrjwqb/the_downfall_of_annas_archive_is_fishy/) addresses the shutdown and publishing ecosystem. Attribution and rumors in the comments lack new evidence. | Distinguish publicly reported litigation from unverified causal speculation. Discussion does not establish restoration or the cause of the shutdown. Hot/new indexes still lag. |
| [r/trackers](https://www.reddit.com/r/trackers/) | A [security discussion in the current hot listing](https://www.reddit.com/r/trackers/comments/1ys66l1/hostingbydesign_pwned_again/) relays an alleged new data-breach notice from a hosting provider. | This notice has not been independently verified; no evidence links it to this project or the original archive service. New-post indexing remains incomplete. |

**Security note:** independently verify credible public announcements before trusting third-party claims of reopening or membership sales. Do not rely on community links, page text, or reachability dots when deciding whether to provide credentials or make payments.

<!-- COMMUNITY_WATCH:END -->

[Community watch and selection criteria](docs/community-watch.en.md)

## Source status monitoring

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

[Source check methodology](docs/source-status.en.md) · [Architecture and maintenance](docs/architecture.md#architecture-and-maintenance)

## Save Anna · Preservation status

[![Save Anna community project spotlight](docs/assets/save-anna.svg)](https://saveanna.org/)

Save Anna is a community-run dashboard that uses ATor to report archive swarm health. It is separate from Anna’s Rebirth and Anna’s Archive.

**[Visit the Save Anna dashboard ↗](https://saveanna.org/)** · [ATor tool](https://github.com/Project-ELYX/ATor)

**Website**　🟢 Dashboard page responded · checked 2026-12-21 08:30 UTC

**Dashboard snapshot**　2026-12-21 08:10 UTC · [Save Anna public statistics](https://saveanna.org/)

| Total | Dead | Critical | Fragile | Healthy |
| ---: | ---: | ---: | ---: | ---: |
| **25,386** | 6,343 | 2,789 | 10,024 | 6,230 |

These are swarm counts reported by Save Anna, not file counts or evidence that the original Anna’s Archive service has returned. This is a dated snapshot; visit the project dashboard for the latest figures.

## Edition example: The Maritime Kingdoms

> **Target edition: Wei Yuan’s *Illustrated Treatise on the Maritime Kingdoms* · 1852 · 100 volumes**
>
> **Catalog record:** [Kobe University holding](https://ci.nii.ac.jp/ncid/BC14741083) establishes the date and volume count.
>
> **Surviving scans:** [National Library of China scan index (volumes 1–100)](docs/haiguo-tuzhi-1852.en.md) links to each volume’s Wikimedia Commons file description page.
>
> **Online transcription:** [Wikisource, volume 100](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100) provides readable text, not scans of that printing.

**A different edition:** [Academia Sinica catalogs the 1847 edition in 60 volumes](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015). Same title, different edition.

## Search books and mirrors

Enter a **title or ISBN** to compare records returned by different sources. Exact matches require an ISBN reported by the source. Results show whether a record is readable, may be borrowable, has an audiobook or has unverified reading access. Related editions found by a follow-up title search are labeled separately.

Run the following commands from the repository directory with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python probe.py
```

Open the [local search interface](http://127.0.0.1:8765). Try `The Federalist Papers` or use `9780451528810` to look up the Signet edition. The app uses your computer’s network. A source timeout is shown alongside results that did return.

## Contributors and contributions

| Contributor | Published contributions |
| --- | --- |
| [@zeyuShawn](https://github.com/zeyuShawn) | Started the project and supplied leads for Chinese seeding tutorials. [Published the seeding index](docs/anna-archive-seeding.md) · [Created the contribution guide and report templates](https://github.com/zeyuShawn/annas-rebirth/commit/523fcd94af7f23ea52895a619deb53208bb5735c) · [Added the historical edition example](https://github.com/zeyuShawn/annas-rebirth/commit/55c80896679a8431bb253bb470cc61f60fe3b224) · [Implemented cross-source search and source checks](probe.py) |

The Chinese video tutorial was made by 西洲 (Xizhou). See the [tutorial index](docs/anna-archive-seeding.md#中文教程) for the original link and verification notes.

[Community issues](https://github.com/zeyuShawn/annas-rebirth/issues) · [Pull requests](https://github.com/zeyuShawn/annas-rebirth/pulls) · [GitHub contributors](https://github.com/zeyuShawn/annas-rebirth/graphs/contributors)

## Contribute

Use a [source report](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml) to add a tutorial or a reliable source. Use an [edition match report](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=match-report.yml) for a mismatch involving a title, translation or edition. See the [contribution guide (Chinese)](CONTRIBUTING.md) to edit documentation or contribute code.

## License

The project’s code is available under the [MIT License](LICENSE). Third-party catalogs and content remain subject to their respective licenses.

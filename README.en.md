<p align="center">
  <img src="docs/assets/hero-en.png" width="100%" alt="Anna’s Rebirth · Preserve Anna’s Archive. Find the right edition.">
</p>
<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>
<p align="center">
  <a href="#help-preserve-the-archive"><strong>Start seeding</strong></a> ·
  <a href="#search-books-and-mirrors">Local search</a> · <a href="#source-status">Source status</a> ·
  <a href="#contributors-and-contributions">Contributions</a>
</p>
<p align="center"><code>Python 3.10+</code> · <a href="LICENSE">MIT</a></p>

Anna’s Rebirth is a community project focused on preserving Anna’s Archive and helping people find material again. It brings together seeding guides and community preservation tools. The local search compares catalog records, public texts and mirror responses.

> [!TIP]
> **Have spare storage? Help preserve another copy.**
>
> Pick a torrent that fits your available space, then use qBittorrent to confirm that it is seeding. See the [seeding guide and resource index (Chinese)](docs/anna-archive-seeding.md).

## Help preserve the archive

![Two ways to help preserve the archive. Seed with spare storage, or verify tutorials and report broken links.](docs/assets/participation-en.png)

| What you want to do | Where to start |
| --- | --- |
| Seed for the first time | [Seeding guide and resource index (Chinese)](docs/anna-archive-seeding.md) |
| Find torrents that fit your available disk space | [ATor storage filter](https://project-elyx.github.io/ATor/) |
| See which collections lack complete copies | [Swarm health and history](https://aa.bence.gay/) |
| Add a tutorial or report a broken link | [Submit a resource or source report](https://github.com/zeyuShawn/annas-rebirth/issues/new?template=source-report.yml) |

## Architecture and goals

![Public catalogs feed cross-source search. Site responses and torrent observations feed status checks. Community guides and feedback help more people participate in preservation.](docs/assets/project-architecture-en.png)

Search results retain the evidence for each edition and show what can be read or borrowed. The status table records when each source was checked. The seeding guide explains how to take part.

## Search books and mirrors

Enter a **title or ISBN** to compare records returned by different sources. Exact matches require an ISBN reported by the source. Results show whether a record is readable, may be borrowable, has an audiobook or has unverified reading access. Related editions found by a follow-up title search are labeled separately.

Run the following commands from the repository directory with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python probe.py
```

Open the [local search interface](http://127.0.0.1:8765). Try `The Federalist Papers` or use `9780451528810` to look up the Signet edition. The app uses your computer’s network. A source timeout is shown alongside results that did return.

<details>
<summary>Edition verification example. The 1852 edition of Wei Yuan’s Illustrated Treatise on the Maritime Kingdoms</summary>

| What the source provides | Evidence |
| --- | --- |
| Catalog record for the 1852 edition in 100 volumes | [Kobe University holding](https://ci.nii.ac.jp/ncid/BC14741083) |
| Scan of one volume from the 1852 printing | [National Library of China scan of volume 48](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf) |
| A different edition from 1847 in 60 volumes | [Academia Sinica catalog](https://ccts.sinica.edu.tw/catalog/detail.php?num=0015) |
| Online transcription of volume 100 | [Wikisource text](https://zh.wikisource.org/wiki/%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97/%E5%8D%B7100) |

</details>

## Source status

The table covers catalogs, lending platforms and community preservation projects. A sample search checks whether a source returns individual records. A page response only verifies that the tested page is reachable from the probe’s network. Search and borrowing permissions may vary.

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

Use the local app’s source check to test from your network. Maintainers can run `python probe.py --refresh-readme` to refresh both language versions. The original references included [Libby](https://en.wikipedia.org/wiki/Libby_(service)) and a [search link for SLUM](https://www.google.com/search?q=Shadow+Library+Uptime+Monitor+%28SLUM%29+open-slum). The name and URL of another preservation project mentioned in the reference remain unverified.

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

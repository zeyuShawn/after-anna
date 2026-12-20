<p align="center">
  <img src="docs/assets/hero-en.png" width="880" alt="Anna’s Rebirth · Preserve Anna’s Archive. Find the right edition.">
</p>
<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

A community project for archive preservation and cross-source catalog search. Help keep another copy, or check that you’ve found the edition you need.

## Choose where to start

- **[Help preserve the archive →](docs/anna-archive-seeding.md)** (Chinese). Find a task that fits your disk space, verify a guide, or report a source.
- **[Check a book’s edition ↓](#edition-example-the-maritime-kingdoms)**. See how catalog records, scans, and transcriptions differ, without installing anything.

## Edition example: The Maritime Kingdoms

> **Target edition: Wei Yuan’s *Illustrated Treatise on the Maritime Kingdoms* · 1852 · 100 volumes**
>
> **Catalog record:** [Kobe University holding](https://ci.nii.ac.jp/ncid/BC14741083) establishes the date and volume count.
>
> **Surviving scan:** [National Library of China, volume 48](https://commons.wikimedia.org/wiki/File%3ANLC403-312001063009-17872_%E6%B5%B7%E5%9C%8B%E5%9C%96%E5%BF%97_%E5%8D%B7%E5%9B%9B%E5%8D%81%E5%85%AB.pdf) documents one volume, not the complete set.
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

## Source status

<!-- SOURCE_STATUS:START -->

Last checked 2026-12-20 06:40:26 UTC from the network running the probe.

25 checks: 7/7 sample searches returned records; 17 page checks, 1 data API check.

<!-- SOURCE_STATUS:END -->

A page response shows reachability only, not search or lending access. **[See full source status](docs/source-status.en.md)** · [Architecture and maintenance](docs/architecture.md#architecture-and-maintenance)

## Community watch

[Read the Reddit threads and comment digest](docs/community-watch.en.md). Community reports are kept separate from measured status.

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

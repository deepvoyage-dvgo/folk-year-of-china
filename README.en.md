<div align="center">

# Folk Year of China · 民俗节历

**An open dataset of Chinese folk festivals**

Local names, customs, timing rules and dated occurrences of festivals across China, with a public source behind every fact.

[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA)
[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-2026.12-11A3AA.svg)](CHANGELOG.md)
[![Festivals](https://img.shields.io/badge/festivals-462-orange.svg)](data/festivals.csv)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)](scripts/validate_release.py)
[![Validate data](https://github.com/deepvoyage-dvgo/folk-year-of-china/actions/workflows/validate-data.yml/badge.svg)](https://github.com/deepvoyage-dvgo/folk-year-of-china/actions/workflows/validate-data.yml)
[![GitHub Stars](https://img.shields.io/github/stars/deepvoyage-dvgo/folk-year-of-china?style=social)](https://github.com/deepvoyage-dvgo/folk-year-of-china)

**English** · [中文](README.md) · [Browse online](https://folk.beontempo.com/?lang=en) · [Data dictionary](data/README.en.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

</div>

---

Folk Year of China records folk festivals and seasonal celebrations across China: local names, customs, timing rules, dated occurrences and the sources behind them. You are free to download, cite and reuse the data, and local readers are welcome to add festivals or correct errors. To browse by date or on a map, visit **[folk.beontempo.com](https://folk.beontempo.com/?lang=en)**.

Published by Terra Tempo (beontempo.com), produced by DVGO (deepvoyage.ai).

## Download the data

Current version **2026.12**: 462 festivals, 462 occurrences in 2026, 602 public sources.

| File | What it is for |
|---|---|
| [Festivals CSV](data/festivals.csv) | Names, region, category, description and timing rule of each festival |
| [Occurrences CSV](data/occurrences.csv) | Dates in a given year and how each date was verified |
| [Sources CSV](data/sources.csv) | Public sources, their type and when they were checked |
| [Full JSON](data/festivals.json) | Everything in one file, for scripts and apps |
| [Lunar calendar table](data/lunar_months.csv) | First day of each lunar month, used for dates derived from lunar rules |

Open any file above to view or download it, or use **Code → Download ZIP** on the repository page to get everything. When you use the data in research or writing, please note the version (see the [Changelog](CHANGELOG.md)). Fields and how the tables link are described in the [data dictionary](data/README.en.md).

Festival names are given in Chinese, with English names where we have them. Descriptions are written in Chinese.

## Reading the data

A festival can have several occurrences, in one year or across years. This version covers 2026, and every date has one of three statuses:

- **Announced** (68): an organiser's notice, a government website or a news report directly supports the date.
- **Derived** (199): converted from a verified lunar-calendar rule; `date_note` explains the conversion. Check the year's announcement before you travel.
- **Unknown** (195): no publicly verifiable date was found for this year.

Heritage registers can confirm that a tradition exists; specific dates need a notice or report. Every fact can be traced to a row in the sources table. Each festival also links to its page on the website (`page_url`), with its location on the map.

## Add a festival from your hometown

Open an [issue](https://github.com/deepvoyage-dvgo/folk-year-of-china/issues/new/choose) and choose "New festival" or "Correction". Tell us the local name, where it takes place, the fact to add or correct, and a public link that supports it. A maintainer checks the source, includes accepted changes in a later version and replies in the issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation and licence

Please cite as "Folk Year of China: An open dataset of Chinese folk festivals, Terra Tempo, version 2026.12" and link to https://folk.beontempo.com/. Machine-readable citation: [CITATION.cff](CITATION.cff).

- Data files and Terra Tempo's original text: [CC BY 4.0](LICENSE-DATA). You may use, adapt and share them with attribution.
- Validation script: [Apache-2.0](LICENSE).
- Web pages linked in the sources table belong to their owners and are not covered by these licences.
- For use of the names "Terra Tempo", "民俗节历" and "Folk Year of China", see [TRADEMARKS.md](TRADEMARKS.md).

Copyright questions: chenyu.zhang@guardforceai.com

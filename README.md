<div align="center">

# 民俗节历 · Folk Year of China

**中国民俗节庆开放资料库**

各地节庆的名称、习俗、举办规律和年度日程，每一条事实都附公开出处。

[![数据许可 CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA)
[![代码许可 Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![版本](https://img.shields.io/badge/version-2026.12-11A3AA.svg)](CHANGELOG.md)
[![节庆数](https://img.shields.io/badge/festivals-462-orange.svg)](data/festivals.csv)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-3776AB.svg)](scripts/validate_release.py)
[![数据校验](https://github.com/deepvoyage-dvgo/folk-year-of-china/actions/workflows/validate-data.yml/badge.svg)](https://github.com/deepvoyage-dvgo/folk-year-of-china/actions/workflows/validate-data.yml)
[![GitHub Stars](https://img.shields.io/github/stars/deepvoyage-dvgo/folk-year-of-china?style=social)](https://github.com/deepvoyage-dvgo/folk-year-of-china)

[English](README.en.md) · **中文** · [在线浏览](https://folk.beontempo.com/) · [数据说明](data/README.md) · [更新记录](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md)

</div>

---

民俗节历记录中国各地的民俗节庆与岁时活动，包括地方名称、习俗、举办规律、年度日程和出处。资料可以下载、引用，也接受当地读者补充和勘误。想按日期或在地图上浏览，请访问 **[folk.beontempo.com](https://folk.beontempo.com/)**。

由 Terra Tempo（beontempo.com）发布，DVGO（deepvoyage.ai）制作。

## 下载数据

当前版本 **2026.12**：收录 462 项节庆、462 条 2026 年日程、602 条公开出处。

| 文件 | 可以用来做什么 |
|---|---|
| [节庆资料 CSV](data/festivals.csv) | 查节庆名称、地区、类别、说明和举办规律 |
| [年度日程 CSV](data/occurrences.csv) | 查某一年的活动日期和核验状态 |
| [出处 CSV](data/sources.csv) | 查公开来源、来源类型和核对日期 |
| [完整 JSON](data/festivals.json) | 批量处理数据，或接入自己的应用 |
| [农历对照](data/lunar_months.csv) | 「按规律推算」日期所用的农历月初一对照 |

点表格里的文件可以单独查看和下载；要一次下载全部，点仓库页面的 **Code → Download ZIP**。做研究、写文章或复用数据时，请记下所用的版本号（见[更新记录](CHANGELOG.md)）。字段和表间关联见[数据说明](data/README.md)。

## 怎样读这份资料

每项节庆可以有多个年度、多个场次的日程。本版日程覆盖 2026 年，分三种状态：

- **已公布**（68 条）：有主办方公告、政府网站或媒体报道直接支持当年日期。
- **按规律推算**（199 条）：按经核实的农历举办规律换算，`date_note` 写明换算依据，以当年公告为准。
- **暂无经核实的日期**（195 条）：本版没有找到可公开核对的当年日期。

非遗名录可以佐证项目身份，具体活动日期则需要对应的公告或报道。每一条事实都能在出处表里回查。每项节庆都附有网站详情页链接（`page_url`），可以在网站上查看地图位置和更多介绍。

## 补充家乡的节庆

在 [Issues](https://github.com/deepvoyage-dvgo/folk-year-of-china/issues/new/choose) 选择「新增节庆」或「资料勘误」，写清当地名称、举办地区、希望补充或修改的事实，以及可以公开访问的出处。维护人核对后，会把采纳的修改纳入后续版本，并在 Issue 里回复。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 引用与许可

引用时请注明「民俗节历 · 中国民俗节庆开放资料库，Terra Tempo，版本 2026.12」，并链接 https://folk.beontempo.com/。机器可读的引用信息见 [CITATION.cff](CITATION.cff)。

- 数据文件和自有说明文字：[CC BY 4.0](LICENSE-DATA)，可以自由使用、改编和再发布，须注明出处。
- 校验脚本：[Apache-2.0](LICENSE)。
- 出处表里链接的网页属于各自的权利人，不在上述许可范围内。
- 「Terra Tempo」「民俗节历」「Folk Year of China」的名称使用见 [TRADEMARKS.md](TRADEMARKS.md)。

版权问题请联系：chenyu.zhang@guardforceai.com

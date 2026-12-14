# 数据说明 · [English](README.en.md)

版本 2026.12，日程覆盖 2026 年。所有文件为 UTF-8 编码。`festivals.json` 包含全部内容；三张 CSV 是同一份数据的表格版本，可以用 `festival_id` 和出处 ID 关联。

## festivals.json

| 字段 | 说明 |
|---|---|
| `schema_version` | 数据格式版本，本版为 `1.0` |
| `dataset_version` | 数据版本，例如 `2026.12` |
| `coverage_years` | 日程覆盖的年份 |
| `festivals` | 节庆列表（结构同下面的 festivals.csv，地区为嵌套对象 `region`） |
| `occurrences` | 年度日程列表 |
| `sources` | 出处列表 |

## festivals.csv（主键 `id`）

| 列 | 说明 |
|---|---|
| `id` | 稳定 ID，跨版本不变 |
| `name_zh` / `name_en` | 中文名 / 英文名（英文名可能为空） |
| `category` | 类别代码：`fire` 火舞、`lantern` 灯会、`procession` 游神巡游、`ritual` 祭祀、`ethnic` 少数民族节庆、`dance` 歌舞、`ice` 冰雪、`fair` 庙会社火、`heritage` 非遗节庆、`boat` 龙舟 |
| `province` `province_en` `city` `county` `place` | 举办地区。只公开经过核对的粒度，未核对的层级为空。台湾、香港、澳门写作 `台湾省` / `Taiwan, China`、`香港特别行政区` / `Hong Kong, China`、`澳门特别行政区` / `Macao, China` |
| `aliases_zh` | 当地别名（JSON 数组） |
| `description_zh` | 说明文字（Terra Tempo 自有文案） |
| `description_source_ids` | 支持说明文字的出处 ID（JSON 数组） |
| `tradition_rule` | 举办规律（JSON 对象：`text_zh` 文字说明；农历规律另有 `lunar_month`、`lunar_day_start`、`lunar_day_end`） |
| `tradition_source_ids` | 支持举办规律的出处 ID |
| `frequency` | 举办频次，如 `annual-lunar`（每年按农历）、`annual-solar`（每年按公历） |
| `heritage` | 非遗身份（JSON 数组，每项含 `name` 名录中的项目名称、`level` 名录层级（`national` 国家级）、`source_ids`）。列入名录说明这项传统存在，不代表某一年的举办日期 |
| `identity_source_ids` | 证明这项节庆存在、名称与地区无误的出处 ID |
| `page_url` | 该节庆在民俗节历网站上的详情页 |

## occurrences.csv（主键 `occurrence_id`，`festival_id` 关联 festivals）

| 列 | 说明 |
|---|---|
| `occurrence_id` | `<节庆ID>-<年份>-<两位序号>`，日期勘误时沿用原 ID |
| `year` / `seq` | 年份 / 同一年内的场次序号 |
| `date_status` | `announced` 已公布；`derived` 按规律推算；`unknown` 暂无经核实的日期 |
| `start_date` / `end_date` | `YYYY-MM-DD`；未知为空。跨年活动保留原始结束日期 |
| `date_note` | 日程说明或推算依据 |
| `source_ids` | 支持该日程的出处 ID（JSON 数组；`unknown` 可为空） |

## sources.csv（主键 `source_id`）

| 列 | 说明 |
|---|---|
| `title` / `url` | 出处标题与公开链接 |
| `kind` | `organizer` 主办方、`government` 政府、`heritage_registry` 非遗名录、`media` 媒体、`other_public` 其他公开来源 |
| `checked_on` | 维护人实际核对该链接的日期 |

## lunar_months.csv

「按规律推算」日期所用的农历月初一对照：`year` 公历年、`lunar_year` 农历年干支、`month` 农历月、`leap` 是否闰月、`first_day` 初一的公历日期、`days` 该月天数（未知为空）、`source_url` 对照表来源。

## 读取示例

```python
import csv, json
data = json.load(open('data/festivals.json', encoding='utf-8'))
sources = {s['source_id']: s for s in data['sources']}
for o in data['occurrences']:
    if o['date_status'] != 'unknown':
        print(o['festival_id'], o['start_date'], [sources[i]['url'] for i in o['source_ids']])

fests = {r['id']: r for r in csv.DictReader(open('data/festivals.csv', encoding='utf-8'))}
```

数组和对象类的 CSV 单元格是紧凑 JSON，用 `json.loads` 读取；空单元格表示没有值。

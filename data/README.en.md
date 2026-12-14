# Data dictionary · 数据说明

Version 2026.12, occurrences for 2026. All files are UTF-8. `festivals.json` holds everything; the three CSV files are the same data as tables, linked by `festival_id` and source IDs. [中文版](README.md)

## festivals.json

| Field | Meaning |
|---|---|
| `schema_version` | Format version, `1.0` in this release |
| `dataset_version` | Data version, e.g. `2026.12` |
| `coverage_years` | Years covered by the occurrences |
| `festivals` | Festivals (same fields as festivals.csv; the region is a nested `region` object) |
| `occurrences` | Dated occurrences |
| `sources` | Sources |

## festivals.csv (key `id`)

| Column | Meaning |
|---|---|
| `id` | Stable ID that does not change between versions |
| `name_zh` / `name_en` | Chinese name / English name (English may be empty) |
| `category` | `fire` fire rites, `lantern` lanterns, `procession` deity processions, `ritual` rituals, `ethnic` ethnic-minority festivals, `dance` song and dance, `ice` ice and snow, `fair` temple fairs, `heritage` heritage festivals, `boat` dragon boats |
| `province` `province_en` `city` `county` `place` | Where it takes place, only to the level that was checked; unchecked levels are empty. Taiwan, Hong Kong and Macao are written `台湾省` / `Taiwan, China`, `香港特别行政区` / `Hong Kong, China`, `澳门特别行政区` / `Macao, China` |
| `aliases_zh` | Local names (JSON array) |
| `description_zh` | Description in Chinese (Terra Tempo's original text) |
| `description_source_ids` | Sources supporting the description (JSON array) |
| `tradition_rule` | Timing rule (JSON object: `text_zh`; lunar rules also have `lunar_month`, `lunar_day_start`, `lunar_day_end`) |
| `tradition_source_ids` | Sources supporting the timing rule |
| `frequency` | How often it is held, e.g. `annual-lunar` (yearly by the lunar calendar), `annual-solar` (yearly by the Gregorian calendar) |
| `heritage` | Heritage listings (JSON array of `name` as written in the register, `level` such as `national`, and `source_ids`). A listing shows that the tradition exists, not when it takes place in a given year |
| `identity_source_ids` | Sources showing the festival exists under this name in this place |
| `page_url` | The festival's page on the Folk Year of China website |

## occurrences.csv (key `occurrence_id`; `festival_id` links to festivals)

| Column | Meaning |
|---|---|
| `occurrence_id` | `<festival id>-<year>-<two-digit number>`; kept when a date is corrected |
| `year` / `seq` | Year / number of the occurrence within that year |
| `date_status` | `announced`, `derived` (converted from a lunar rule) or `unknown` |
| `start_date` / `end_date` | `YYYY-MM-DD`, empty when unknown. Events that run into the next year keep their real end date |
| `date_note` | Notes on the dates or how they were derived (Chinese) |
| `source_ids` | Sources supporting the dates (JSON array; may be empty for `unknown`) |

## sources.csv (key `source_id`)

| Column | Meaning |
|---|---|
| `title` / `url` | Title and public link |
| `kind` | `organizer`, `government`, `heritage_registry`, `media` or `other_public` |
| `checked_on` | Date a maintainer last opened and checked the link |

## lunar_months.csv

First day of each lunar month, used for `derived` dates: `year` Gregorian year, `lunar_year` lunar year name, `month` lunar month, `leap` leap month or not, `first_day` Gregorian date of day 1, `days` days in the month (empty if not yet known), `source_url` where the table comes from.

## Example

```python
import csv, json
data = json.load(open('data/festivals.json', encoding='utf-8'))
sources = {s['source_id']: s for s in data['sources']}
for o in data['occurrences']:
    if o['date_status'] != 'unknown':
        print(o['festival_id'], o['start_date'], [sources[i]['url'] for i in o['source_ids']])

fests = {r['id']: r for r in csv.DictReader(open('data/festivals.csv', encoding='utf-8'))}
```

Array and object cells in the CSV files are compact JSON; read them with `json.loads`. An empty cell means no value.

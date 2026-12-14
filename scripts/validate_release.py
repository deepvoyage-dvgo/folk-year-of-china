#!/usr/bin/env python3
"""
validate_release.py — 校验「民俗节历 · 中国民俗节庆开放资料库」数据包。只用 Python 标准库，不需要网络或令牌。

用法（在数据包根目录）：
    python3 scripts/validate_release.py .            # 日常校验：结构、引用、日期、CSV 与 JSON 一致
    python3 scripts/validate_release.py . --release  # 正式发布前：另外要求至少 1 条节庆、没有 {{…}} 占位符

Validate the Folk Year of China open dataset. Standard library only.
"""
import csv, json, os, re, sys

SCHEMA_VERSION = '1.0'
SITE = 'https://folk.beontempo.com/'
FILES = {
    'README.md', 'README.en.md', 'CONTRIBUTING.md', 'CITATION.cff', 'CHANGELOG.md', 'LICENSE', 'LICENSE-DATA', 'NOTICE', 'TRADEMARKS.md',
    'licenses/cc-by-4.0-legalcode.txt', 'data/README.md', 'data/README.en.md', 'data/festivals.json', 'data/festivals.csv',
    'data/occurrences.csv', 'data/sources.csv', 'data/lunar_months.csv', 'scripts/validate_release.py',
    '.github/ISSUE_TEMPLATE/correction.yml', '.github/ISSUE_TEMPLATE/new-festival.yml', '.github/workflows/validate-data.yml',
}
CATEGORIES = {'fire', 'lantern', 'procession', 'ritual', 'ethnic', 'dance', 'ice', 'fair', 'heritage', 'boat'}
SOURCE_KINDS = {'organizer', 'government', 'heritage_registry', 'media', 'other_public'}
DATE_STATUS = {'announced', 'derived', 'unknown'}
# 港澳台写法与网站一致 / Hong Kong, Macao and Taiwan are written as on the website
SPECIAL_REGIONS = {'台湾省': 'Taiwan, China', '香港特别行政区': 'Hong Kong, China', '澳门特别行政区': 'Macao, China'}
FEST_COLS = ['id', 'name_zh', 'name_en', 'category', 'province', 'province_en', 'city', 'county', 'place', 'aliases_zh',
             'description_zh', 'description_source_ids', 'tradition_rule', 'tradition_source_ids', 'frequency', 'heritage',
             'identity_source_ids', 'page_url']
OCC_COLS = ['occurrence_id', 'festival_id', 'year', 'seq', 'date_status', 'start_date', 'end_date', 'date_note', 'source_ids']
SRC_COLS = ['source_id', 'title', 'url', 'kind', 'checked_on']
JSON_CELLS = {'aliases_zh', 'description_source_ids', 'tradition_rule', 'tradition_source_ids', 'heritage', 'identity_source_ids', 'source_ids'}
ID_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
# 不应出现在公开包里的内容：内部字段、封面图床、内部地址
FORBIDDEN_ANYWHERE = ['cdn.deepvoyage.ai', 'www.beontempo.com/folkyear', 'gitlab.guardforceai.cn', 'harbor.guardforceai.cn',
                      'localhost', '127.0.0.1', 'hdslb.com', 'ytimg.com', 'upload.wikimedia.org']
FORBIDDEN_DATA_KEYS = ['"confidence"', '"verified"', '"social"', '"internal_note"', '"reviewer"', '"reviewed_on"', '"cover"', '"grade"']
EMAIL_RE = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')


def rd(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def jdump(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


def cell(k, v):
    if k in JSON_CELLS:
        return jdump(v) if v not in (None, [], {}) else ''
    return '' if v is None else str(v)


def valid_date(s):
    if not isinstance(s, str) or not DATE_RE.match(s):
        return False
    y, m, d = map(int, s.split('-'))
    if not 1 <= m <= 12:
        return False
    mdays = [31, 29 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return 1 <= d <= mdays


def read_csv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        rows = list(csv.reader(fh))
    return (rows[0], rows[1:]) if rows else ([], [])


def validate(root, release=False):
    E, W = [], []
    err, warn = E.append, W.append

    got = set()
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x != '.git']
        for f in files:
            got.add(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/'))
    for f in sorted(FILES - got):
        err('缺少文件 missing file: ' + f)
    for f in sorted(got - FILES):
        err('白名单外的文件 file not in the release list: ' + f)
    if E:
        return E, W

    try:
        data = json.loads(rd(os.path.join(root, 'data/festivals.json')))
    except ValueError as ex:
        return ['data/festivals.json 不是合法 JSON: %s' % ex], W
    if data.get('schema_version') != SCHEMA_VERSION:
        err('schema_version 应为 ' + SCHEMA_VERSION)
    ver = str(data.get('dataset_version') or '')
    if not re.match(r'^\d{4}\.\d{2}$', ver):
        err('dataset_version 格式应为 YYYY.MM')
    years = data.get('coverage_years') or []
    if not years or not all(isinstance(y, int) for y in years):
        err('coverage_years 应为年份列表')
    F, O, S = data.get('festivals') or [], data.get('occurrences') or [], data.get('sources') or []

    sids = {}
    for s in S:
        sid = s.get('source_id')
        if not sid or sid in sids:
            err('出处 ID 缺失或重复: %s' % sid); continue
        sids[sid] = s
        if not ID_RE.match(sid): err('出处 ID 格式不对: ' + sid)
        if not s.get('title'): err('出处 %s 缺少标题' % sid)
        if not str(s.get('url') or '').startswith('https://'): err('出处 %s 的链接应为 https://' % sid)
        if s.get('kind') not in SOURCE_KINDS: err('出处 %s 的类型不在词表里: %s' % (sid, s.get('kind')))
        if not valid_date(s.get('checked_on')): err('出处 %s 的核对日期不合法' % sid)
    used = set()

    def refs(owner, ids, what, need=True):
        if not isinstance(ids, list):
            err('%s：%s 应为列表' % (owner, what)); return
        if need and not ids:
            err('%s：%s 没有出处' % (owner, what))
        for i in ids:
            if i not in sids: err('%s：%s 引用了不存在的出处 %s' % (owner, what, i))
            used.add(i)

    fids = {}
    for f in F:
        fid = f.get('id')
        if not fid or fid in fids:
            err('节庆 ID 缺失或重复: %s' % fid); continue
        fids[fid] = f
        if not ID_RE.match(fid): err('节庆 ID 格式不对: ' + fid)
        if not f.get('name_zh'): err(fid + '：缺少中文名')
        if f.get('category') not in CATEGORIES: err('%s：分类不在词表里: %s' % (fid, f.get('category')))
        r = f.get('region') or {}
        if not r.get('province'): err(fid + '：缺少省份')
        if not r.get('province_en'): err(fid + '：缺少省份英文名')
        if r.get('province') in SPECIAL_REGIONS and r.get('province_en') != SPECIAL_REGIONS[r['province']]:
            err('%s：%s 的英文应写作 %s' % (fid, r['province'], SPECIAL_REGIONS[r['province']]))
        if '台湾' in (r.get('province') or '') and r.get('province') != '台湾省':
            err('%s：台湾地区省份应写作 台湾省' % fid)
        refs(fid, f.get('identity_source_ids'), '节庆身份')
        if f.get('description_zh'): refs(fid, f.get('description_source_ids'), '说明文字')
        elif f.get('description_source_ids'): err(fid + '：没有说明文字却列了说明出处')
        if f.get('tradition_rule'):
            if not (f['tradition_rule'] or {}).get('text_zh'): err(fid + '：举办规律缺少文字')
            refs(fid, f.get('tradition_source_ids'), '举办规律')
        for h in f.get('heritage') or []:
            if not h.get('name') or not h.get('level'): err(fid + '：非遗项目缺少名称或级别')
            refs(fid, h.get('source_ids'), '非遗身份')
        pu = str(f.get('page_url') or '')
        if not (pu.startswith(SITE + 'festival/') and pu.endswith('/')): err('%s：page_url 应指向 %sfestival/<id>/' % (fid, SITE))

    oids = set(); by_f = {}
    for o in O:
        oid, fid = o.get('occurrence_id'), o.get('festival_id')
        if not oid or oid in oids:
            err('日程 ID 缺失或重复: %s' % oid); continue
        oids.add(oid)
        if fid not in fids: err('%s：对应的节庆 %s 不存在' % (oid, fid)); continue
        y, seq = o.get('year'), o.get('seq')
        if y not in years: err('%s：年份 %s 不在 coverage_years 里' % (oid, y))
        if oid != '%s-%s-%02d' % (fid, y, seq if isinstance(seq, int) else 0): err('%s：日程 ID 应为 <节庆ID>-<年>-<两位序号>' % oid)
        st = o.get('date_status'); s, e = o.get('start_date'), o.get('end_date')
        if st not in DATE_STATUS: err('%s：date_status 不在词表里: %s' % (oid, st)); continue
        if st == 'unknown':
            if s is not None or e is not None: err(oid + '：日期未知时开始、结束日期都应为空')
            refs(oid, o.get('source_ids'), '日程', need=False)
        else:
            if not valid_date(s): err(oid + '：开始日期不合法')
            elif str(s)[:4] != str(y): err(oid + '：开始日期不在该年份')
            if e is not None and not valid_date(e): err(oid + '：结束日期不合法')
            if valid_date(s) and valid_date(e) and e < s: err(oid + '：结束日期早于开始日期')
            refs(oid, o.get('source_ids'), '日程')
            if st == 'derived' and not o.get('date_note'): err(oid + '：推算日期必须写明换算依据 date_note')
        by_f.setdefault((fid, y), []).append(st)
    for fid in fids:
        for y in years:
            sts = by_f.get((fid, y))
            if not sts: err('%s：%s 年没有日程行（无经核实日期时应写 unknown）' % (fid, y))
            elif 'unknown' in sts and len(sts) > 1: err('%s：%s 年已有日程时不应再写 unknown' % (fid, y))
    for sid in sids:
        if sid not in used: err('出处 %s 没有被任何记录引用' % sid)

    # CSV 与 JSON 一致
    flat = []
    for f in F:
        r = dict(f); r.update(f.get('region') or {}); flat.append(r)
    for rel, cols, rows in (('data/festivals.csv', FEST_COLS, flat), ('data/occurrences.csv', OCC_COLS, O), ('data/sources.csv', SRC_COLS, S)):
        head, body = read_csv(os.path.join(root, rel))
        if head != cols:
            err('%s 的列与说明不一致' % rel); continue
        if len(body) != len(rows):
            err('%s 有 %d 行，JSON 里有 %d 条' % (rel, len(body), len(rows))); continue
        for i, (b, r) in enumerate(zip(body, rows)):
            exp = [cell(k, r.get(k)) for k in cols]
            if b != exp:
                bad = [cols[j] for j in range(len(cols)) if j >= len(b) or b[j] != exp[j]]
                err('%s 第 %d 行与 JSON 不一致（%s）' % (rel, i + 2, ', '.join(bad))); break
    head, body = read_csv(os.path.join(root, 'data/lunar_months.csv'))
    if head != ['year', 'lunar_year', 'month', 'leap', 'first_day', 'days', 'source_url']:
        err('data/lunar_months.csv 的列与说明不一致')
    else:
        for b in body:
            if len(b) != 7 or not valid_date(b[4]) or not b[6].startswith('https://'): err('data/lunar_months.csv 有不合法的行: %s' % b); break

    # 内容扫描
    for rel in sorted(FILES):
        if rel in ('LICENSE', 'licenses/cc-by-4.0-legalcode.txt', 'scripts/validate_release.py'):
            continue
        text = rd(os.path.join(root, rel))
        for bad in FORBIDDEN_ANYWHERE:
            if bad in text: err('%s 含有不应公开的内容: %s' % (rel, bad))
        if rel.startswith('data/') and not rel.startswith('data/README'):
            for k in FORBIDDEN_DATA_KEYS:
                if k in text: err('%s 含有内部字段 %s' % (rel, k))
            if EMAIL_RE.search(text): err(rel + ' 含有邮箱地址')
        if '{{' in text:
            (err if release else warn)('%s 还有未填的占位符 {{…}}' % rel)
    if release:
        if not F: err('正式发布至少需要 1 条节庆')
        cff = rd(os.path.join(root, 'CITATION.cff'))
        if ('version: "%s"' % ver) not in cff: err('CITATION.cff 的版本号与 dataset_version 不一致')
        if ver not in rd(os.path.join(root, 'CHANGELOG.md')): err('CHANGELOG.md 没有写本版 ' + ver)
    return E, W


def main(argv):
    args = [a for a in argv if not a.startswith('--')]
    root = args[0] if args else '.'
    release = '--release' in argv
    errors, warnings = validate(root, release=release)
    for w in warnings:
        print('提示 warning: ' + w)
    for e in errors:
        print('错误 error: ' + e)
    if errors:
        print('校验未通过：%d 个错误。Validation failed.' % len(errors))
        return 1
    print('校验通过%s。Validation passed.' % ('（正式发布模式）' if release else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

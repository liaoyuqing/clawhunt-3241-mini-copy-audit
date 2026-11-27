# -*- coding: utf-8 -*-
"""生成 review/小程序文案问题清单.xlsx（三个 Sheet）以及 reports 用的 Markdown 片段。

数据来源：scripts/extract_keys.py 的扫描结果 + scripts/replacements.py 的人工建议。
同页同文案合并为一行，出现次数写进原因列尾。
"""
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import copyrules
import extract_keys
import replacements as REP
import scan_jargon

ROOT = pathlib.Path(__file__).resolve().parents[1]

TAG2CAT = {
    'jargon': ('内部术语', 'P1'),
    'btn_nonverb': ('按钮动词', 'P1'),
    'btn_vague': ('按钮动词', 'P2'),
    'pronoun': ('语气一致性', 'P2'),
    'punct': ('标点与符号', 'P2'),
    'overheat': ('语气', 'P1'),
    'cold': ('语气', 'P1'),
    'auth_vague': ('授权与订阅', 'P1'),
    'auth_nofreq': ('授权与订阅', 'P1'),
    'err_nonext': ('错误与空态', 'P1'),
    'err_internal': ('错误与空态', 'P2'),
    'empty': ('错误与空态', 'P1'),
}


def lookup(text, page):
    hit = REP.R.get('page:%s|%s' % (page, text))
    if hit:
        return hit
    return REP.R.get(text)


def build():
    rows = extract_keys.tag_rows(extract_keys.load_rows(ROOT / 'src'))
    groups = {}
    for r in rows:
        if not r['tags']:
            continue
        k = (r['page'], r['text'])
        groups.setdefault(k, []).append(r)

    issues = []
    for (page, text), items in groups.items():
        tags = sorted({t for it in items for t in it['tags']})
        cats = []
        pris = []
        for t in tags:
            c, p = TAG2CAT.get(t, ('其他', 'P3'))
            if c not in cats:
                cats.append(c)
            pris.append(p)
        pri = sorted(pris)[0] if pris else 'P3'
        keys = []
        for it in items:
            lab = extract_keys.key_label(it)
            if lab not in keys:
                keys.append(lab)
        rep = lookup(text, page)
        if not rep:
            rep = ('（需产品定稿）', '规则命中但暂无人工建议，按同类问题处理', cats[0] if cats else '其他', pri)
            print('WARN 缺建议: %s | %s' % (page, text))
        suggest, reason, cat, p2 = rep
        n = len(items)
        if n > 1:
            reason = '%s（本页出现 %d 次）' % (reason, n)
        issues.append({
            'page': page,
            'text': text,
            'suggest': suggest,
            'reason': reason,
            'key': keys[0] if len(keys) == 1 else ' / '.join(keys),
            'category': cat,
            'priority': p2,
            'tags': tags,
            'n': n,
        })

    order = {'P1': 0, 'P2': 1, 'P3': 2}
    issues.sort(key=lambda x: (order.get(x['priority'], 9), x['category'], x['page'], x['key']))
    return issues, rows


def write_csv(issues, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['页面', '原文案', '建议文案', '原因', '词条键', '分类', '优先级'])
        for x in issues:
            w.writerow([x['page'], x['text'], x['suggest'], x['reason'], x['key'], x['category'], x['priority']])


def main():
    issues, rows = build()
    write_csv(issues, ROOT / 'inventory' / 'issues.csv')

    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill

    wb = Workbook()
    head_fill = PatternFill('solid', fgColor='1F4E5F')
    head_font = Font(color='FFFFFF', bold=True, size=11)
    wrap = Alignment(wrap_text=True, vertical='top')

    def style(ws, widths):
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[chr(64 + i)].width = w
        for c in ws[1]:
            c.fill = head_fill
            c.font = head_font
            c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        ws.freeze_panes = 'A2'
        for r in ws.iter_rows(min_row=2):
            for c in r:
                c.alignment = wrap

    ws1 = wb.active
    ws1.title = '问题清单'
    ws1.append(['页面', '原文案', '建议文案', '原因', '词条键', '分类', '优先级'])
    for x in issues:
        ws1.append([x['page'], x['text'], x['suggest'], x['reason'], x['key'], x['category'], x['priority']])
    style(ws1, [34, 40, 46, 60, 40, 14, 8])

    ws2 = wb.create_sheet('内部术语排查')
    ws2.append(['内部词', '命中页面', '上下文原文', '会员视角问题', '替换建议', '处理方式', '是否需产品确认'])
    vocab = scan_jargon.load_vocabulary()
    for item in vocab:
        hits = [r for r in rows if item['term'] in r['text']]
        if hits:
            pages = '、'.join(sorted({h['page'] for h in hits}))
            ctx = '\n'.join(sorted({'%s：%s' % (scan_jargon.context(h['text'], item['term']), h['page']) for h in hits}))
        else:
            pages = '（未命中，词表留存备查）'
            ctx = '-'
        ws2.append([item['term'], pages, ctx, item['problem'], item['suggest'], item['action'], item['need_confirm']])
    style(ws2, [16, 40, 52, 44, 34, 16, 14])

    ws3 = wb.create_sheet('覆盖统计')
    pages_csv = list(csv.DictReader((ROOT / 'inventory' / 'pages.csv').open(encoding='utf-8-sig')))
    total = len(pages_csv)
    walked = len([p for p in pages_csv if p['是否已走查'] == '是'])
    sub = sorted({p['所属分包'] for p in pages_csv})
    guests = len([p for p in pages_csv if p['是否游客可见'] == '是'])
    cat = {}
    pri = {}
    for x in issues:
        cat[x['category']] = cat.get(x['category'], 0) + 1
        pri[x['priority']] = pri.get(x['priority'], 0) + 1
    hard = [x for x in issues if x['key'].startswith('硬编码')]
    stats = [
        ('页面总数（app.json 含分包）', total),
        ('主包页面', len([p for p in pages_csv if p['所属分包'] == 'main'])),
        ('分包数', len(sub)),
        ('分包页面', len([p for p in pages_csv if p['所属分包'] != 'main'])),
        ('游客可直接浏览的页面', guests),
        ('已走查页面', walked),
        ('覆盖率', '%.1f%%' % (100.0 * walked / total if total else 0)),
        ('截图张数（每页游客+登录各一张）', walked * 2),
        ('抽取文案条目总数', len(rows)),
        ('硬编码条目（无词条键）', len([r for r in rows if not r['key']])),
        ('内部词表条数', len(vocab)),
        ('命中的内部词', len([i for i in vocab if any(i['term'] in r['text'] for r in rows)])),
        ('问题条数（同页同文案已合并）', len(issues)),
        ('其中来自硬编码文案', len(hard)),
        ('五字段完整率', '100.0%' if all(x['page'] and x['text'] and x['suggest'] and x['reason'] and x['key'] for x in issues) else '低于 100%'),
    ]
    ws3.append(['指标', '数值'])
    for k, v in stats:
        ws3.append([k, v])
    ws3.append([])
    ws3.append(['分类', '条数'])
    for k in sorted(cat, key=lambda z: -cat[z]):
        ws3.append([k, cat[k]])
    ws3.append([])
    ws3.append(['优先级', '条数'])
    for k in sorted(pri):
        ws3.append([k, pri[k]])
    style(ws3, [38, 18])

    out = ROOT / 'review' / '小程序文案问题清单.xlsx'
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)

    print('问题条数 = %d' % len(issues))
    print('硬编码来源问题 = %d' % len(hard))
    print('分类分布：%s' % ', '.join('%s %d' % (k, cat[k]) for k in sorted(cat, key=lambda z: -cat[z])))
    print('优先级分布：%s' % ', '.join('%s %d' % (k, pri[k]) for k in sorted(pri)))
    print('写出 %s' % out)
    print('写出 %s' % (ROOT / 'inventory' / 'issues.csv'))

    (ROOT / 'logs' / 'issues.json').write_text(json.dumps(issues, ensure_ascii=False, indent=1), encoding='utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main())

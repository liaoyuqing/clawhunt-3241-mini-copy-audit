#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""枚举小程序全部页面（含分包），生成 inventory/pages.csv 并核对截图覆盖。

页面清单真源是 src/app.json；src/pages.json 是同一份清单的声明式副本，两者不一致直接报错。
用法：python scripts/enum_pages.py [--src src] [--out inventory/pages.csv]
"""
import argparse
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]

# 游客态是否能看到该页业务内容（否 = 游客进页面只看到登录引导）
GUEST_VISIBLE = {
    'pages/directory/index': True,
    'pages/match/index': True,
    'pages/events/index': True,
    'pages/about/index': True,
    'subpkg/me/pages/agreement/index': True,
}

STATES = ('游客', '登录')


def load_app(src):
    return json.loads((src / 'app.json').read_text(encoding='utf-8'))


def flatten(app):
    pages = []
    for p in app.get('pages', []):
        pages.append({'path': p, 'pkg': 'main', 'pkgroot': ''})
    for sp in app.get('subPackages', []):
        for p in sp.get('pages', []):
            pages.append({'path': sp['root'] + '/' + p, 'pkg': sp.get('name') or sp['root'], 'pkgroot': sp['root']})
    return pages


def cross_check(src, pages):
    pj = json.loads((src / 'pages.json').read_text(encoding='utf-8'))
    declared = [p['path'] for p in pj.get('pages', [])]
    for sp in pj.get('subPackages', []):
        for p in sp.get('pages', []):
            declared.append(p['path'])
    from_app = [p['path'] for p in pages]
    return declared == from_app, declared, from_app


def shot_name(pkg, page, state):
    slug = page.rstrip('/').split('/')[-2]
    return '%s-%s-%s.png' % (pkg, slug, state)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'src'))
    ap.add_argument('--shots', default=str(ROOT / 'shots'))
    ap.add_argument('--out', default=str(ROOT / 'inventory' / 'pages.csv'))
    args = ap.parse_args()
    src = pathlib.Path(args.src)
    shots = pathlib.Path(args.shots)
    app = load_app(src)
    pages = flatten(app)
    ok, declared, from_app = cross_check(src, pages)
    subs = app.get('subPackages', [])

    rows = []
    missing = []
    for p in pages:
        pkg = p['path'].split('/')[1] if p['pkgroot'] else 'main'
        files_ok = all((src / (p['path'] + '.' + ext)).exists() for ext in ('wxml', 'wxss', 'ts', 'json'))
        rec = []
        for st in STATES:
            sp = shots / shot_name(pkg, p['path'], st)
            rec.append(sp.exists())
            if not sp.exists():
                missing.append(sp.name)
        rows.append({
            'path': p['path'],
            'pkg': pkg,
            'guest': GUEST_VISIBLE.get(p['path'], False),
            'walked': files_ok and all(rec),
            'shots': rec,
        })

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['页面路径', '页面名', '所属分包', '是否游客可见', '是否已走查'])
        for r in rows:
            name = r['path'].split('/')[-2]
            w.writerow([r['path'], name, r['pkg'], '是' if r['guest'] else '否', '是' if r['walked'] else '否'])

    walked = [r for r in rows if r['walked']]
    rate = 100.0 * len(walked) / len(rows) if rows else 0.0
    print('app.json 页面总数 = %d' % len(rows))
    print('主包页面 = %d' % len([r for r in rows if r['pkg'] == 'main']))
    print('分包数 = %d（%s）' % (len(subs), ', '.join(s.get('name', s['root']) for s in subs)))
    print('分包页面 = %d' % len([r for r in rows if r['pkg'] != 'main']))
    print('pages.json 与 app.json 一致性 = %s' % ('一致' if ok else '不一致'))
    print('已走查 = %d / %d，覆盖率 = %.1f%%' % (len(walked), len(rows), rate))
    print('缺图 = %d 张' % len(missing))
    for m in missing:
        print('  - %s' % m)
    print('')
    print('| 页面 | 分包 | 游客可见 | 已走查 | 截图 |')
    print('| --- | --- | --- | --- | --- |')
    for r in rows:
        marks = ', '.join('%s:%s' % (st, '有' if r['shots'][i] else '缺') for i, st in enumerate(STATES))
        print('| %s | %s | %s | %s | %s |' % (r['path'], r['pkg'], '是' if r['guest'] else '否', '是' if r['walked'] else '否', marks))
    print('')
    print('写出 %s' % out)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

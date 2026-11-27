#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 src 里抽出全部界面文案，生成 inventory/keys.csv。

四类来源：
  1. locales/zh-CN/*.json  词条（键值对，唯一真源）
  2. 各页面 .wxml 里的硬编码文本节点与 placeholder
  3. 各页面 .ts 里 wx.showToast / wx.showModal 的提示语
  4. 各页面 .json 的 navigationBarTitleText

用法：python scripts/extract_keys.py [--src src] [--out inventory/keys.csv]
"""
import argparse
import csv
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import copyrules

ROOT = pathlib.Path(__file__).resolve().parents[1]
CN = re.compile(r'[\u4e00-\u9fa5]')
TEXT_NODE = re.compile(r'>([^<>]+)<')
ATTR_TEXT = re.compile(r'(?:placeholder|title)="([^"]*)"')
TS_TOAST = re.compile(r"showToast\(\{\s*title:\s*'([^']+)'")
TS_MODAL = re.compile(r"(?:title|content):\s*'([^']+)'")


def load_page_map(src: pathlib.Path) -> dict:
    app = json.loads((src / 'app.json').read_text(encoding='utf-8'))
    mapping = {}
    for p in app.get('pages', []):
        mapping[p.split('/')[-2]] = p
    for sp in app.get('subPackages', []):
        root = sp['root']
        for p in sp.get('pages', []):
            full = root + '/' + p
            mapping[full.split('/')[-2]] = full
    return mapping


PAGE_ALIAS = {'common': '(全页共用)', 'applyDetail': 'pages/apply-detail/index'}


def page_of_path(rel: str, page_map: dict) -> str:
    parts = rel.replace('\\', '/').split('/')
    if 'pages' not in parts:
        return '(共享模块)'
    i = parts.index('pages')
    seg = parts[i + 1] if i + 1 < len(parts) else ''
    if seg in page_map:
        return page_map[seg]
    if i + 2 < len(parts):
        cand = '/'.join(parts[i - 1: i + 3]) if i >= 1 else '/'.join(parts[i: i + 3])
        if cand in page_map.values():
            return cand
    return ''


def load_rows(src: pathlib.Path):
    page_map = load_page_map(src)
    rows = []

    # 1) 词条 JSON
    for jf in sorted((src / 'locales' / 'zh-CN').glob('*.json')):
        data = json.loads(jf.read_text(encoding='utf-8'))
        page = PAGE_ALIAS.get(jf.stem) or page_map.get(jf.stem, '(未映射:%s)' % jf.stem)
        lines = jf.read_text(encoding='utf-8').splitlines()
        for k, v in data.items():
            line_no = 0
            for idx, ln in enumerate(lines, 1):
                if '"' + k + '"' in ln:
                    line_no = idx
                    break
            rows.append({
                'key': k,
                'text': v,
                'page': page,
                'reldir': 'src/' + jf.relative_to(src).as_posix(),
                'line': line_no,
                'kind': 'locale',
                'is_button': bool(re.search(r'(action|cta|btn|submit)', k)),
            })

    # 2) wxml 硬编码
    for wf in sorted(src.rglob('*.wxml')):
        page = page_of_path(wf.relative_to(src).as_posix(), page_map)
        for idx, ln in enumerate(wf.read_text(encoding='utf-8').splitlines(), 1):
            is_button = ('bindtap' in ln) or ('catchtap' in ln) or ('btn' in ln)
            cands = [m.group(1).strip() for m in TEXT_NODE.finditer(ln)]
            cands += [m.group(1).strip() for m in ATTR_TEXT.finditer(ln)]
            for text in cands:
                clean = re.sub(r'\{\{[^}]*\}\}', '', text).strip()
                if not clean or not CN.search(clean):
                    continue
                rows.append({
                    'key': '',
                    'text': clean,
                    'page': page,
                    'reldir': 'src/' + wf.relative_to(src).as_posix(),
                    'line': idx,
                    'kind': 'wxml-hardcoded',
                    'is_button': is_button,
                })

    # 3) ts 提示语
    for tf in sorted(src.rglob('*.ts')):
        page = page_of_path(tf.relative_to(src).as_posix(), page_map)
        content = tf.read_text(encoding='utf-8')
        for idx, ln in enumerate(content.splitlines(), 1):
            for rx in (TS_TOAST, TS_MODAL):
                for m in rx.finditer(ln):
                    text = m.group(1).strip()
                    if not CN.search(text):
                        continue
                    rows.append({
                        'key': '',
                        'text': text,
                        'page': page,
                        'reldir': 'src/' + tf.relative_to(src).as_posix(),
                        'line': idx,
                        'kind': 'ts-hardcoded',
                        'is_button': False,
                    })

    # 4) 页面 json 导航标题
    for jf in sorted(src.rglob('*.json')):
        if 'locales' in jf.parts:
            continue
        try:
            data = json.loads(jf.read_text(encoding='utf-8'))
        except Exception:
            continue
        if not isinstance(data, dict) or 'navigationBarTitleText' not in data:
            continue
        page = page_of_path(jf.relative_to(src).as_posix(), page_map)
        rows.append({
            'key': '',
            'text': data['navigationBarTitleText'],
            'page': page,
            'reldir': 'src/' + jf.relative_to(src).as_posix(),
            'line': 2,
            'kind': 'json-hardcoded',
            'is_button': False,
        })

    # 同一个文件同一行同一句只保留一条（showToast 会被两条正则同时命中）
    uniq = []
    seen = set()
    for r in rows:
        sig = (r['reldir'], r['line'], r['text'], r['kind'])
        if sig in seen:
            continue
        seen.add(sig)
        uniq.append(r)
    return uniq


def vocab_terms() -> list:
    import scan_jargon
    return [t['term'] for t in scan_jargon.load_vocabulary()]


def tag_rows(rows):
    terms = vocab_terms()
    page_texts = {}
    for r in rows:
        page_texts.setdefault(r['page'], []).append(r['text'])
    for r in rows:
        r['tags'] = copyrules.classify(r['text'], r['page'], r['is_button'], terms, page_texts)
    return rows


def key_label(r) -> str:
    if r['key']:
        return r['key']
    return '硬编码 %s:%d' % (r['reldir'], r['line'])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'src'))
    ap.add_argument('--out', default=str(ROOT / 'inventory' / 'keys.csv'))
    args = ap.parse_args()
    src = pathlib.Path(args.src)
    rows = tag_rows(load_rows(src))
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['词条键', '当前文案', '所在页面', '疑点标签', '来源文件', '行号', '是否按钮'])
        for r in rows:
            w.writerow([key_label(r), r['text'], r['page'], ' '.join(sorted(set(r['tags']))),
                        r['reldir'], r['line'], '是' if r['is_button'] else '否'])
    by_kind = {}
    for r in rows:
        by_kind[r['kind']] = by_kind.get(r['kind'], 0) + 1
    tagged = [r for r in rows if r['tags']]
    print('src = %s' % src)
    print('词条总数 = %d' % len(rows))
    for k in sorted(by_kind):
        print('  %-16s %d' % (k, by_kind[k]))
    print('带疑点标签 = %d' % len(tagged))
    print('硬编码条目 = %d' % len([r for r in rows if not r['key']]))
    print('写出 %s' % out)
    return 0


if __name__ == '__main__':
    sys.exit(main())

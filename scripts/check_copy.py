#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按 copyrules 的口径统计词条命中，并支持替换预演。

用法：
  python scripts/check_copy.py                 # 现状扫描
  python scripts/check_copy.py --rehearsal     # 把 review/rehearsal-patch.json 的 8 条建议套回词条副本再扫，打印前后对比
"""
import argparse
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import copyrules
import extract_keys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def scan(src: pathlib.Path):
    rows = extract_keys.tag_rows(extract_keys.load_rows(src))
    counts = {}
    examples = {}
    for r in rows:
        for tag in set(r['tags']):
            counts[tag] = counts.get(tag, 0) + 1
            examples.setdefault(tag, []).append({'page': r['page'], 'key': extract_keys.key_label(r), 'text': r['text']})
    return rows, counts, examples


def print_counts(counts, rows):
    print('| 规则 | 说明 | 分类 | 优先级 | 命中条数 |')
    print('| --- | --- | --- | --- | --- |')
    total = 0
    for rid in copyrules.RULE_META:
        label, cat, pri = copyrules.RULE_META[rid]
        n = counts.get(rid, 0)
        total += n
        print('| %s | %s | %s | %s | %d |' % (rid, label, cat, pri, n))
    print('')
    print('词条总数 = %d，带疑点标签 = %d，命中标签合计 = %d' % (
        len(rows), len([r for r in rows if r['tags']]), total))
    hard = [r for r in rows if not r['key']]
    hard_hit = [r for r in hard if r['tags']]
    print('硬编码条目 = %d，其中带疑点 = %d' % (len(hard), len(hard_hit)))
    seen = {}
    for r in rows:
        if r['tags']:
            seen.setdefault(r['text'], []).append(r)
    dup = {k: v for k, v in seen.items() if len(v) > 1}
    print('同一句问题文案在多处重复 = %d 组，涉及行 = %d' % (len(dup), sum(len(v) for v in dup.values())))
    for k, v in sorted(dup.items(), key=lambda kv: -len(kv[1]))[:5]:
        print('  %s x%d  %s' % (k, len(v), ', '.join(sorted({x['page'] for x in v}))))


def rehearsal():
    src = ROOT / 'src'
    dst = ROOT / 'review' / 'rehearsal' / 'src'
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('*.js'))
    patch = json.loads((ROOT / 'review' / 'rehearsal-patch.json').read_text(encoding='utf-8'))
    for item in patch:
        p = dst / item['file']
        data = json.loads(p.read_text(encoding='utf-8'))
        old = data.get(item['key'])
        if old is None:
            print('WARN: 词条不存在 %s' % item['key'])
            continue
        data[item['key']] = item['new']
        p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('替换 %-28s %s  ->  %s' % (item['key'], old, item['new']))
    print('')
    rows_a, counts_a, _ = scan(src)
    rows_b, counts_b, _ = scan(dst)
    print('| 规则 | 预演前 | 预演后 | 变化 |')
    print('| --- | --- | --- | --- |')
    total_a = total_b = 0
    for rid in copyrules.RULE_META:
        a = counts_a.get(rid, 0)
        b = counts_b.get(rid, 0)
        total_a += a
        total_b += b
        if a or b:
            print('| %s | %d | %d | %+d |' % (rid, a, b, b - a))
    print('')
    print('命中标签合计：%d -> %d（%+d）' % (total_a, total_b, total_b - total_a))
    print('带疑点标签的词条：%d -> %d' % (
        len([r for r in rows_a if r['tags']]), len([r for r in rows_b if r['tags']])))
    assert total_b < total_a, '替换预演后命中数没有下降，说明 8 条建议没落到词条上'
    print('预演断言通过：替换后同类命中数下降')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'src'))
    ap.add_argument('--rehearsal', action='store_true')
    ap.add_argument('--json', default=str(ROOT / 'logs' / 'check_copy.json'))
    args = ap.parse_args()
    if args.rehearsal:
        rehearsal()
        return 0
    rows, counts, examples = scan(pathlib.Path(args.src))
    print_counts(counts, rows)
    out = pathlib.Path(args.json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({'counts': counts, 'examples': {k: v[:5] for k, v in examples.items()}}, ensure_ascii=False, indent=2), encoding='utf-8')
    print('写出 %s' % out)
    return 0


if __name__ == '__main__':
    sys.exit(main())

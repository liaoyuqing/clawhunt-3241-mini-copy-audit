#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 docs/backend-vocabulary.md 的内部词表，在小程序**全量词条**上检索内部术语。

输出：逐词命中页面、上下文原文、三类处理建议分布、需产品确认清单。
用法：python scripts/scan_jargon.py [--src src] [--json logs/jargon.json]
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import extract_keys

ROOT = pathlib.Path(__file__).resolve().parents[1]
VOCAB = ROOT / 'docs' / 'backend-vocabulary.md'


def load_vocabulary(path=VOCAB):
    items = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 7 or not cells[0].isdigit():
            continue
        items.append({
            'idx': int(cells[0]),
            'term': cells[1],
            'backend': cells[2],
            'problem': cells[3],
            'action': cells[4],
            'need_confirm': cells[5],
            'suggest': cells[6],
        })
    return items


def context(text: str, term: str, width: int = 12) -> str:
    i = text.find(term)
    if i < 0:
        return text
    start = max(0, i - width)
    end = min(len(text), i + len(term) + width)
    return ('…' if start > 0 else '') + text[start:end] + ('…' if end < len(text) else '')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(ROOT / 'src'))
    ap.add_argument('--json', default=str(ROOT / 'logs' / 'jargon.json'))
    args = ap.parse_args()
    rows = extract_keys.tag_rows(extract_keys.load_rows(pathlib.Path(args.src)))
    vocab = load_vocabulary()

    hits = []
    for item in vocab:
        term = item['term']
        term_hits = []
        for r in rows:
            if term in r['text']:
                term_hits.append({
                    'page': r['page'],
                    'key': extract_keys.key_label(r),
                    'text': r['text'],
                    'context': context(r['text'], term),
                    'source': '%s:%d' % (r['reldir'], r['line']),
                })
        hits.append({'term': term, 'item': item, 'hits': term_hits})

    total_terms = len(vocab)
    hit_terms = [h for h in hits if h['hits']]
    total_hits = sum(len(h['hits']) for h in hits)
    pages = sorted({x['page'] for h in hits for x in h['hits']})

    print('内部词表条数 = %d' % total_terms)
    print('命中的内部词条数 = %d' % len(hit_terms))
    print('词条级命中次数 = %d' % total_hits)
    print('命中页面数 = %d' % len(pages))
    print('')
    print('| # | 内部词 | 命中页面 | 命中次数 | 上下文原文 | 处理方式 | 需产品确认 |')
    print('| --- | --- | --- | --- | --- | --- | --- |')
    for h in hits:
        item = h['item']
        if h['hits']:
            pg = ', '.join(sorted({x['page'] for x in h['hits']}))
            ctx = '<br>'.join(x['context'] for x in h['hits'][:3])
            print('| %d | %s | %s | %d | %s | %s | %s |' % (
                item['idx'], h['term'], pg, len(h['hits']), ctx, item['action'], item['need_confirm']))
        else:
            print('| %d | %s | （未命中） | 0 | - | %s | %s |' % (item['idx'], h['term'], item['action'], item['need_confirm']))

    dist = {}
    for h in hit_terms:
        a = h['item']['action']
        dist[a] = dist.get(a, 0) + 1
    print('')
    print('处理方式分布（按命中的词计）：')
    for k, v in sorted(dist.items()):
        print('  %-12s %d' % (k, v))
    confirm = [h['term'] for h in hit_terms if h['item']['need_confirm'] == '是']
    print('需产品确认（命中且标记为是）：%s' % ('、'.join(confirm) if confirm else '无'))

    out = pathlib.Path(args.json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        'terms_total': total_terms,
        'terms_hit': len(hit_terms),
        'hits_total': total_hits,
        'pages': pages,
        'detail': [{'term': h['term'], 'action': h['item']['action'],
                    'need_confirm': h['item']['need_confirm'], 'hits': h['hits']} for h in hits],
    }, ensure_ascii=False, indent=2), encoding='utf-8')
    print('')
    print('写出 %s' % out)
    return 0


if __name__ == '__main__':
    sys.exit(main())

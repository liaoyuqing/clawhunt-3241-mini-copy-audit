#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 src/locales/zh-CN/*.json 合并成 src/utils/locale-zh.ts。

词条 JSON 是唯一真源；小程序运行时不读 JSON 文件，改文案后要重跑本脚本再 tsc。
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOC = ROOT / 'src' / 'locales' / 'zh-CN'
OUT = ROOT / 'src' / 'utils' / 'locale-zh.ts'


def main() -> int:
    merged = {}
    dup = []
    for p in sorted(LOC.glob('*.json')):
        data = json.loads(p.read_text(encoding='utf-8'))
        for k, v in data.items():
            if k in merged:
                dup.append(k)
            merged[k] = v
    if dup:
        print('重复词条键:', dup)
        return 1
    lines = [
        '// 自动生成：源文件 src/locales/zh-CN/*.json，生成脚本 scripts/build_locales.py，请勿手改。',
        'export const ZH: { [key: string]: string } = {',
    ]
    for k in sorted(merged):
        lines.append('  ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(merged[k], ensure_ascii=False) + ',')
    lines.append('};')
    lines.append('')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text('\n'.join(lines), encoding='utf-8')
    print('written %s' % OUT.relative_to(ROOT))
    print('locale files: %d, keys: %d' % (len(list(LOC.glob('*.json'))), len(merged)))
    return 0


if __name__ == '__main__':
    sys.exit(main())

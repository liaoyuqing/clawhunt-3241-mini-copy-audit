# -*- coding: utf-8 -*-
"""把 review/走查说明.pdf 渲染成 PNG 预览，用于确认 PDF 能正常打开、中文不丢字。

依赖 pypdfium2（pip install pypdfium2）。产物落在 logs/pdf-preview/。
"""
import pathlib
import sys

import pypdfium2 as pdfium

ROOT = pathlib.Path(__file__).resolve().parents[1]
PDF = ROOT / 'review' / '走查说明.pdf'
OUT = ROOT / 'logs' / 'pdf-preview'


def main():
    if not PDF.exists():
        print('缺少 %s，请先跑 python scripts/build_pdf.py' % PDF)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    pdf = pdfium.PdfDocument(str(PDF))
    for i in range(len(pdf)):
        img = pdf[i].render(scale=1.6).to_pil()
        p = OUT / ('p%d.png' % (i + 1))
        img.save(p)
        print('%s  %dx%d' % (p.relative_to(ROOT), img.size[0], img.size[1]))
    print('共 %d 页，全部渲染成功' % len(pdf))
    return 0


if __name__ == '__main__':
    sys.exit(main())

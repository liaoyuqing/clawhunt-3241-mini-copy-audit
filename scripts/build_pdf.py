# -*- coding: utf-8 -*-
"""把 review/走查说明.md 渲染成 review/走查说明.pdf（reportlab + 微软雅黑）。

只支持本项目用到的 Markdown 子集：标题、段落、无序列表、表格、代码块、行内加粗/代码。
"""
import pathlib
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / 'review' / '走查说明.md'
OUT = ROOT / 'review' / '走查说明.pdf'
FONT = 'C:/Windows/Fonts/msyh.ttc'


def register_font():
    for name, idx in (('MSYH', 0), ('MSYH-Bold', 1)):
        pdfmetrics.registerFont(TTFont(name, FONT, subfontIndex=idx))
    pdfmetrics.registerFontFamily('MSYH', normal='MSYH', bold='MSYH-Bold',
                                  italic='MSYH', boldItalic='MSYH-Bold')


def esc(s):
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<font face="MSYH" color="#1F4E5F">\1</font>', s)
    return s


def styles():
    ss = getSampleStyleSheet()
    s = {}
    s['h1'] = ParagraphStyle('h1', parent=ss['Heading1'], fontName='MSYH-Bold', fontSize=18,
                             leading=26, spaceBefore=6, spaceAfter=12, textColor=colors.HexColor('#12333F'))
    s['h2'] = ParagraphStyle('h2', parent=ss['Heading2'], fontName='MSYH-Bold', fontSize=14,
                             leading=21, spaceBefore=14, spaceAfter=8, textColor=colors.HexColor('#1F4E5F'))
    s['h3'] = ParagraphStyle('h3', parent=ss['Heading3'], fontName='MSYH-Bold', fontSize=11.5,
                             leading=18, spaceBefore=10, spaceAfter=6, textColor=colors.HexColor('#2B6B5F'))
    s['body'] = ParagraphStyle('body', fontName='MSYH', fontSize=9.8, leading=16.5,
                               alignment=TA_LEFT, spaceAfter=7, textColor=colors.HexColor('#23282D'))
    s['cell'] = ParagraphStyle('cell', fontName='MSYH', fontSize=8.4, leading=13.5,
                               textColor=colors.HexColor('#23282D'))
    s['cellh'] = ParagraphStyle('cellh', fontName='MSYH-Bold', fontSize=8.8, leading=13.5,
                                textColor=colors.white)
    s['li'] = ParagraphStyle('li', parent=s['body'], leftIndent=12, bulletIndent=2, spaceAfter=3)
    s['code'] = ParagraphStyle('code', fontName='MSYH', fontSize=8.6, leading=13.5,
                               textColor=colors.HexColor('#12333F'), backColor=colors.HexColor('#F3F6F7'),
                               borderPadding=6, leftIndent=4, spaceBefore=4, spaceAfter=8)
    return s


def make_table(rows, st, avail):
    ncol = max(len(r) for r in rows)
    body = []
    for i, r in enumerate(rows):
        r = r + [''] * (ncol - len(r))
        style = st['cellh'] if i == 0 else st['cell']
        body.append([Paragraph(esc(c), style) for c in r])
    if ncol == 2:
        widths = [avail * 0.34, avail * 0.66]
    elif ncol == 3:
        widths = [avail * 0.26, avail * 0.42, avail * 0.32]
    elif ncol == 4:
        widths = [avail * 0.17, avail * 0.36, avail * 0.19, avail * 0.28]
    elif ncol == 8:
        widths = [avail * 0.04, avail * 0.22, avail * 0.24, avail * 0.28, avail * 0.22]
        widths = [avail * x for x in (0.04, 0.20, 0.22, 0.26, 0.16, 0.12)]
    else:
        widths = [avail / ncol] * ncol
    t = Table(body, colWidths=widths[:ncol], repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1F4E5F')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F8F9')]),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CFD8DC')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    return t


def parse(md):
    lines = md.splitlines()
    flow = []
    i = 0
    avail = A4[0] - 40 * mm
    st = styles()
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                buf.append(esc(lines[i]))
                i += 1
            i += 1
            flow.append(Paragraph('<br/>'.join(buf) if buf else ' ', st['code']))
            continue
        if ln.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-|]+\|$', lines[i + 1].strip()):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not re.match(r'^[\s:\-|]+$', ''.join(cells)):
                    rows.append(cells)
                i += 1
            flow.append(make_table(rows, st, avail))
            flow.append(Spacer(1, 8))
            continue
        if ln.startswith('#'):
            level = len(ln) - len(ln.lstrip('#'))
            text = ln[level:].strip()
            key = 'h1' if level == 1 else ('h2' if level == 2 else 'h3')
            flow.append(Paragraph(esc(text), st[key]))
            i += 1
            continue
        if ln.strip().startswith('- '):
            flow.append(Paragraph(esc(ln.strip()[2:]), st['li'], bulletText='•'))
            i += 1
            continue
        if re.match(r'^\d+\.\s', ln.strip()):
            flow.append(Paragraph(esc(re.sub(r'^\d+\.\s', '', ln.strip())), st['li'],
                                  bulletText=re.match(r'^(\d+)\.', ln.strip()).group(1) + '.'))
            i += 1
            continue
        if not ln.strip():
            i += 1
            continue
        flow.append(Paragraph(esc(ln.strip()), st['body']))
        i += 1
    return flow


def main():
    if not pathlib.Path(FONT).exists():
        print('缺少字体 %s，无法生成 PDF' % FONT)
        return 1
    register_font()
    md = SRC.read_text(encoding='utf-8')
    doc = SimpleDocTemplate(str(OUT), pagesize=A4,
                            leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=18 * mm, bottomMargin=18 * mm,
                            title='小程序界面文案走查说明', author='文案走查交付')
    flow = parse(md)

    def deco(canvas, doc_):
        canvas.saveState()
        canvas.setFont('MSYH', 7.6)
        canvas.setFillColor(colors.HexColor('#8A8F99'))
        canvas.drawString(20 * mm, 10 * mm, '小程序界面文案走查说明 · 合序会员空间')
        canvas.drawRightString(A4[0] - 20 * mm, 10 * mm, '第 %d 页' % doc_.page)
        canvas.restoreState()

    doc.build(flow, onFirstPage=deco, onLaterPages=deco)
    print('写出 %s' % OUT)
    print('大小 %.1f KB' % (OUT.stat().st_size / 1024.0))
    return 0


if __name__ == '__main__':
    sys.exit(main())

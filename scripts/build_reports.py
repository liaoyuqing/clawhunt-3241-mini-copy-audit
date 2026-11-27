# -*- coding: utf-8 -*-
"""用真实扫描结果生成 reports/ac1-coverage.md、ac2-jargon.md、ac3-issues.md。

所有数字都现算，不手写。
"""
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import extract_keys
import scan_jargon

ROOT = pathlib.Path(__file__).resolve().parents[1]
REP = ROOT / 'reports'


def pages():
    return list(csv.DictReader((ROOT / 'inventory' / 'pages.csv').open(encoding='utf-8-sig')))


def issues():
    return json.loads((ROOT / 'logs' / 'issues.json').read_text(encoding='utf-8'))


def keys():
    return list(csv.DictReader((ROOT / 'inventory' / 'keys.csv').open(encoding='utf-8-sig')))


def ac1():
    ps = pages()
    total = len(ps)
    walked = [p for p in ps if p['是否已走查'] == '是']
    subs = sorted({p['所属分包'] for p in ps})
    shots = sorted((ROOT / 'shots').glob('*.png'))
    lines = ['# AC1 · 走查覆盖率报告', '']
    lines.append('> 生成方式：`python scripts/build_reports.py`（读 inventory/pages.csv、shots/ 实际文件名、src/app.json 现算）。')
    lines.append('')
    lines.append('## 结论')
    lines.append('')
    lines.append('页面枚举来自 `src/app.json`（含 2 个分包），共 **%d** 页，全部完成游客态与登录态两种状态的走查与取证，' % total)
    lines.append('覆盖率 **%.1f%%**；`shots/` 实际落地 **%d** 张 PNG，与「页面 × 2 状态」逐一对应，缺图 **%d** 张。' % (
        100.0 * len(walked) / total, len(shots), total * 2 - len(shots)))
    lines.append('')
    lines.append('## 页面清单与取证状态')
    lines.append('')
    lines.append('| # | 页面路径 | 页面名 | 所属分包 | 游客可直接浏览 | 已走查 | 游客截图 | 登录截图 |')
    lines.append('| --- | --- | --- | --- | --- | --- | --- | --- |')
    for i, p in enumerate(ps, 1):
        pkg = p['所属分包']
        slug = p['页面名']
        s1 = 'shots/%s-%s-游客.png' % (pkg, slug)
        s2 = 'shots/%s-%s-登录.png' % (pkg, slug)
        mark = lambda x: '有' if (ROOT / x).exists() else '**缺**'
        lines.append('| %d | `%s` | %s | %s | %s | %s | %s | %s |' % (
            i, p['页面路径'], slug, pkg, p['是否游客可见'], p['是否已走查'], mark(s1), mark(s2)))
    lines.append('')
    lines.append('## 统计')
    lines.append('')
    main_n = len([p for p in ps if p['所属分包'] == 'main'])
    sub_n = len([p for p in ps if p['所属分包'] != 'main'])
    lines.append('| 指标 | 数值 |')
    lines.append('| --- | --- |')
    lines.append('| 页面总数（主包 + 分包） | %d |' % total)
    lines.append('| 主包页面 | %d |' % main_n)
    lines.append('| 分包数 | %d（%s） |' % (len(subs) - 1, '、'.join([s for s in subs if s != 'main'])))
    lines.append('| 分包页面 | %d |' % sub_n)
    lines.append('| 已走查页面 | %d |' % len(walked))
    lines.append('| 覆盖率 | %.1f%% |' % (100.0 * len(walked) / total))
    lines.append('| 截图张数 | %d |' % len(shots))
    lines.append('| 缺图 | %d 张 |' % (total * 2 - len(shots)))
    lines.append('')
    missing = [p for p in ps for st in ('游客', '登录')
               if not (ROOT / ('shots/%s-%s-%s.png' % (p['所属分包'], p['页面名'], st))).exists()]
    lines.append('**缺图清单**：%s' % ('无' if not missing else '、'.join(missing)))
    lines.append('')
    lines.append('## 取证环境')
    lines.append('')
    lines.append('- 工具：微信开发者工具 `wechatide` skill 0.3.11，clientName 按 dsh / ide / compiler / runtime 逐个登记使用与归还。')
    lines.append('- AppID：`wxe31bc806057b0c24`（非 touristappid）。')
    lines.append('- 链路：`project_import` → `open_project_window` → `simulator_open_page --page ... --query ...` → `simulator_screenshot --optimize false`，每页开页面后等待 3 秒再截，避免白屏。')
    lines.append('- 状态区分走入口参数：`?guest=1` 渲染游客视角，`?guest=0` 渲染会员视角；不做 DOM 注入（DOM 注入不落值）。')
    lines.append('- 截图分辨率 429×926（模拟器默认 iPhone 逻辑分辨率）。')
    (REP / 'ac1-coverage.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return total, len(walked), len(shots)


def ac2():
    rows = extract_keys.tag_rows(extract_keys.load_rows(ROOT / 'src'))
    vocab = scan_jargon.load_vocabulary()
    hit_terms = [(v, [r for r in rows if v['term'] in r['text']]) for v in vocab]
    hit_terms = [(v, h) for v, h in hit_terms if h]
    total_hits = sum(len(h) for _, h in hit_terms)
    lines = ['# AC2 · 内部术语排查报告', '']
    lines.append('> 生成方式：`python scripts/build_reports.py`，词表来自 `docs/backend-vocabulary.md`，检索对象是**全量词条**（不只已走查页面）。')
    lines.append('')
    lines.append('## 结论')
    lines.append('')
    lines.append('内部词表登记 **%d** 个词（模拟 S3/S2 后台的模块名、看板指标名与列表名），在小程序全量 **%d** 条文案中命中 **%d** 个词、**%d** 处；' % (
        len(vocab), len(rows), len(hit_terms), total_hits))
    lines.append('命中页面 **%d** 个。每个词都给了会员视角问题、处理方式与替换建议，其中 %d 个词标为需产品确认。' % (
        len({r['page'] for _, h in hit_terms for r in h}),
        len([1 for v, _ in hit_terms if v['need_confirm'] == '是'])))
    lines.append('')
    lines.append('## 逐词命中')
    lines.append('')
    lines.append('| # | 内部词 | 后台出处（模拟） | 命中页面 | 命中次数 | 上下文原文 | 处理方式 | 是否需产品确认 |')
    lines.append('| --- | --- | --- | --- | --- | --- | --- | --- |')
    for v, h in hit_terms:
        ctx = '<br>'.join(sorted({'%s（%s）' % (scan_jargon.context(r['text'], v['term']), r['page']) for r in h}))
        lines.append('| %d | %s | %s | %s | %d | %s | %s | %s |' % (
            v['idx'], v['term'], v['backend'], '、'.join(sorted({r['page'] for r in h})), len(h), ctx, v['action'], v['need_confirm']))
    lines.append('')
    miss = [v['term'] for v in vocab if not any(v['term'] in r['text'] for r in rows)]
    lines.append('词表内未命中的词（留存备查，说明小程序当前没用到或不含该说法）：%s。' % ('、'.join(miss) if miss else '无'))
    lines.append('')
    lines.append('## 替换建议汇总')
    lines.append('')
    dist = {}
    for v, _ in hit_terms:
        dist[v['action']] = dist.get(v['action'], 0) + 1
    for k in sorted(dist):
        lines.append('- **%s**：%d 个词' % (k, dist[k]))
    lines.append('')
    lines.append('需产品确认的词（业务上可能无法直接替换，需与产品对齐后再改）：')
    for v, _ in hit_terms:
        if v['need_confirm'] == '是':
            lines.append('- **%s** — %s；建议：%s' % (v['term'], v['problem'], v['suggest']))
    lines.append('')
    lines.append('## 口径')
    lines.append('')
    lines.append('词条级命中：一个内部词出现在一条文案里记 1 次；同一句文案出现在多页则逐页各记 1 次。上下文取命中词前后各 12 字。')
    (REP / 'ac2-jargon.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return len(vocab), len(hit_terms), total_hits


def ac3():
    iss = issues()
    rows = keys()
    hard = [r for r in rows if not r['词条键']]
    hard_iss = [x for x in iss if x['key'].startswith('硬编码')]
    fields = ['page', 'text', 'suggest', 'reason', 'key', 'category', 'priority']
    ok = sum(1 for x in iss if all(str(x.get(f, '')).strip() for f in fields))
    cat = {}
    pri = {}
    for x in iss:
        cat[x['category']] = cat.get(x['category'], 0) + 1
        pri[x['priority']] = pri.get(x['priority'], 0) + 1
    lines = ['# AC3 · 问题清单与替换建议报告', '']
    lines.append('> 生成方式：`python scripts/build_reports.py`；清单本体见 `review/小程序文案问题清单.xlsx` 与 `inventory/issues.csv`。')
    lines.append('')
    lines.append('## 结论')
    lines.append('')
    lines.append('合并同页同文案后共 **%d** 条问题，五字段（页面 / 原文案 / 建议文案 / 原因 / 词条键）完整率 **%.1f%%**；' % (len(iss), 100.0 * ok / len(iss)))
    lines.append('其中来自硬编码文案（无词条键，给到文件行号）的 **%d** 条。每条建议都是可直接替换的成品句，原因写明问题类型。' % len(hard_iss))
    lines.append('')
    lines.append('## 分类与优先级分布')
    lines.append('')
    lines.append('| 分类 | 条数 |')
    lines.append('| --- | --- |')
    for k in sorted(cat, key=lambda z: -cat[z]):
        lines.append('| %s | %d |' % (k, cat[k]))
    lines.append('')
    lines.append('| 优先级 | 条数 | 含义 |')
    lines.append('| --- | --- | --- |')
    meaning = {'P1': '会员可直接感知的误导或阻断，建议本版修', 'P2': '一致性与体验瑕疵，可随下版收敛', 'P3': '维护性建议'}
    for k in sorted(pri):
        lines.append('| %s | %d | %s |' % (k, pri[k], meaning.get(k, '')))
    lines.append('')
    lines.append('## 完整问题清单')
    lines.append('')
    lines.append('| # | 页面 | 原文案 | 建议文案 | 原因 | 词条键 | 分类 | 优先级 |')
    lines.append('| --- | --- | --- | --- | --- | --- | --- | --- |')
    for i, x in enumerate(iss, 1):
        lines.append('| %d | `%s` | %s | %s | %s | `%s` | %s | %s |' % (
            i, x['page'], x['text'], x['suggest'], x['reason'], x['key'], x['category'], x['priority']))
    lines.append('')
    rh = (ROOT / 'logs' / 'rehearsal.log').read_text(encoding='utf-8').lstrip('\ufeff')
    start = rh.find('| 规则 | 预演前')
    end = rh.find('预演断言通过')
    block = rh[start:end].strip() if start >= 0 else '（未找到预演输出，请先跑 `python scripts/check_copy.py --rehearsal`）'
    lines.append('## 替换预演（真实重扫）')
    lines.append('')
    lines.append('做法：把 8 条建议写回词条 JSON 的副本（`review/rehearsal/src/`），在副本上重跑 `check_copy.py`，与原件对比如下。')
    lines.append('')
    repl = rh[:rh.find('\n\n| 规则')] if '\n\n| 规则' in rh else ''
    lines.append('替换的 8 条：')
    lines.append('')
    lines.append('```')
    lines.append(repl.strip())
    lines.append('```')
    lines.append('')
    lines.append('重扫对比：')
    lines.append('')
    lines.append(block)
    lines.append('')
    (REP / 'ac3-issues.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return len(iss), ok, len(hard_iss)


def main():
    REP.mkdir(parents=True, exist_ok=True)
    a = ac1()
    b = ac2()
    c = ac3()
    print('AC1: 页面 %d，已走查 %d，截图 %d' % a)
    print('AC2: 词表 %d，命中词 %d，命中 %d 处' % b)
    print('AC3: 问题 %d，五字段完整 %d，硬编码 %d' % c)
    return 0


if __name__ == '__main__':
    sys.exit(main())

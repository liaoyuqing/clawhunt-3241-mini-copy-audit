#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""文案规则引擎：extract_keys.py 打疑点标签、check_copy.py 统计命中都用这一份口径。"""
import re

# 按钮必须是动词开头；这份表是「不是动词开头 / 语义为空」的按钮文案
NON_VERB_BUTTONS = {'确定', '操作', '全部已读', '下一步', '已读', '好的', '完成'}
# 口语化、动词与结果不对应的按钮
VAGUE_BUTTONS = {'催一下', '弄一下', '搞一下'}

VERB_PREFIXES = (
    '提交', '保存', '申请', '报名', '登录', '查看', '换', '添加', '去', '开启', '关闭',
    '确认', '删除', '编辑', '返回', '发布', '预约', '联系', '升级', '绑定', '上传',
    '下载', '分享', '支付', '购买', '提醒', '邀请', '同意', '拒绝', '撤销', '更新',
    '刷新', '搜索', '筛选', '取消', '退出', '设置', '填写', '选择', '立即', '了解',
)

ERROR_HINTS = ('操作失败', '系统错误', '保存失败', '加载失败', '请求失败', '提交失败', '网络错误')
ERROR_RESCUE = ('重试', '稍后', '客服', '联系我们', '再试', '检查网络', '返回首页')

RULE_META = {
    'jargon': ('内部术语外露', '内部术语', 'P1'),
    'btn_nonverb': ('按钮非动词开头', '按钮动词', 'P1'),
    'btn_vague': ('按钮口语化/动词与结果不符', '按钮动词', 'P2'),
    'pronoun': ('「您」「你」混用', '语气一致性', 'P2'),
    'punct': ('中英文标点混用', '标点与符号', 'P2'),
    'overheat': ('语气过热（感叹号/亲/哦）', '语气', 'P1'),
    'cold': ('语气过冷（纯命令式）', '语气', 'P1'),
    'auth_vague': ('授权说明空泛（未写用途与范围）', '授权与订阅', 'P1'),
    'auth_nofreq': ('订阅说明未写频率与内容', '授权与订阅', 'P1'),
    'err_nonext': ('错误提示无原因无下一步', '错误与空态', 'P1'),
    'err_internal': ('错误提示指向内部角色', '错误与空态', 'P2'),
    'empty': ('空态只有「暂无数据」', '错误与空态', 'P1'),
}

CN = re.compile(r'[\u4e00-\u9fa5]')


def _has_cn(s: str) -> bool:
    return bool(CN.search(s or ''))


def punct_mixed(s: str) -> bool:
    if not _has_cn(s):
        return False
    # 中文后面直接跟半角标点、或半角标点后直接跟中文，即视为混用
    if re.search(r'[\u4e00-\u9fa5][,;:!?]', s):
        return True
    if re.search(r'[,;:!?][\u4e00-\u9fa5]', s):
        return True
    if re.search(r',\s*[\u4e00-\u9fa5]', s):
        return True
    return False


def classify(text: str, page: str, is_button: bool, jargon_terms, page_texts) -> list:
    tags = []
    t = text or ''
    if not t:
        return tags

    for term in jargon_terms:
        if term in t:
            tags.append('jargon')
            break

    if is_button:
        if t in NON_VERB_BUTTONS:
            tags.append('btn_nonverb')
        elif t in VAGUE_BUTTONS:
            tags.append('btn_vague')
        elif not t.startswith(VERB_PREFIXES) and len(t) <= 8:
            tags.append('btn_nonverb')

    blob = ' '.join(page_texts.get(page, []))
    if ('您' in blob) and ('你' in blob):
        if ('您' in t) or ('你' in t):
            tags.append('pronoun')

    if punct_mixed(t):
        tags.append('punct')

    if t.count('！') >= 2 or '亲，' in t or '哦！' in t or '啦！' in t:
        tags.append('overheat')

    if re.match(r'^请(尽快|及时)', t) or re.match(r'^(必须|务必)', t) or ('请尽快' in t):
        tags.append('cold')

    if '为了提供更好的服务' in t:
        tags.append('auth_vague')

    if ('订阅' in t) and len(t) >= 12 and not any(k in t for k in ('每天', '每周', '每月', '频率', '次', '条')):
        tags.append('auth_nofreq')

    if any(h in t for h in ERROR_HINTS):
        if not any(r in t for r in ERROR_RESCUE):
            tags.append('err_nonext')
        if ('管理员' in t) or ('招商专员' in t) or ('后台' in t):
            tags.append('err_internal')

    if t.strip() in ('暂无数据', '暂无内容', '暂无记录'):
        tags.append('empty')

    return tags

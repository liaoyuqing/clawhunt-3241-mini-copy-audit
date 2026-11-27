"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: {
        guest: false,
        tx: {},
        list: []
    },
    onLoad(options) {
        this.setData({
            guest: options.guest === '1',
            tx: {
                title: (0, i18n_1.t)('match.title'),
                subtitle: (0, i18n_1.t)('match.subtitle'),
                apply: (0, i18n_1.t)('match.apply'),
                empty: (0, i18n_1.t)('match.empty'),
                refresh: (0, i18n_1.t)('match.refresh'),
                tip: (0, i18n_1.t)('match.tip'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        this.load(options.scenario || '');
    },
    load(scenario) {
        (0, index_1.getMatches)(scenario).then((res) => {
            if (res.ok && res.data) {
                const list = res.data.map((it) => {
                    it.scoreText = (0, i18n_1.t)('match.score', { n: it.score });
                    return it;
                });
                this.setData({ list });
            }
            else {
                wx.showToast({ title: '操作失败', icon: 'none' });
            }
        });
    },
    onApply() {
        wx.showToast({ title: '申请已提交', icon: 'none' });
    },
    onRefresh() {
        this.load('');
    }
});

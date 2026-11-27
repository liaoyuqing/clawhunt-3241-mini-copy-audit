"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: {
        tx: {},
        filters: [],
        list: [],
        keyword: '',
        guest: false
    },
    onLoad(options) {
        const keyword = options.keyword || '';
        this.setData({
            guest: options.guest === '1',
            keyword,
            filters: [(0, i18n_1.t)('directory.filter.industry'), (0, i18n_1.t)('directory.filter.region'), (0, i18n_1.t)('directory.filter.tags')],
            tx: {
                count: (0, i18n_1.t)('directory.count', { n: 6 }),
                score: (0, i18n_1.t)('directory.score'),
                action: (0, i18n_1.t)('directory.card.action'),
                empty: (0, i18n_1.t)('directory.empty'),
                tip: (0, i18n_1.t)('directory.tip.mixed'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        (0, index_1.getEnterprises)(keyword).then((res) => {
            if (res.ok && res.data) {
                this.setData({ list: res.data });
            }
            else {
                wx.showToast({ title: '加载失败', icon: 'none' });
            }
        });
    },
    onAction() {
        wx.showModal({
            title: '提示',
            content: '企业联系方式需提交对接申请后查看',
            showCancel: false
        });
    }
});

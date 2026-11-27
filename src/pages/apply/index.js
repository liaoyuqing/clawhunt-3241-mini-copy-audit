"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
const ALL = '全部';
Page({
    data: {
        guest: false,
        tx: {},
        tabs: [],
        tab: 0,
        list: []
    },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tabs: [(0, i18n_1.t)('apply.tab.all'), (0, i18n_1.t)('apply.tab.doing'), (0, i18n_1.t)('apply.tab.done')],
            tx: {
                follow: (0, i18n_1.t)('apply.item.follow'),
                action: (0, i18n_1.t)('apply.item.action'),
                empty: (0, i18n_1.t)('apply.empty'),
                tip: (0, i18n_1.t)('apply.tip'),
                cta: (0, i18n_1.t)('apply.cta'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        (0, index_1.getApplications)(options.scenario || '').then((res) => {
            if (res.ok && res.data) {
                this.setData({ list: res.data });
            }
            else {
                wx.showToast({ title: '操作失败', icon: 'none' });
            }
        });
    },
    onTab(e) {
        this.setData({ tab: Number(e.currentTarget.dataset.i) });
    },
    onDetail(e) {
        wx.navigateTo({ url: '/pages/apply-detail/index?id=' + e.currentTarget.dataset.id });
    },
    onNudge() {
        wx.showToast({ title: '已提醒顾问', icon: 'none' });
    },
    onNew() {
        wx.navigateTo({ url: '/subpkg/service/pages/consult/index' });
    },
    onLogin() {
        wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
    }
});

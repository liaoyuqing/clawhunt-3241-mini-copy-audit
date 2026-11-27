"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: { guest: false, tx: {}, list: [] },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tx: {
                hot: (0, i18n_1.t)('events.hot'),
                signup: (0, i18n_1.t)('events.action.signup'),
                empty: (0, i18n_1.t)('events.empty'),
                detail: (0, i18n_1.t)('events.detail'),
                subscribeTip: (0, i18n_1.t)('events.subscribe.tip'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        (0, index_1.getEvents)(options.scenario || '').then((res) => {
            if (res.ok && res.data) {
                this.setData({ list: res.data });
            }
            else {
                wx.showToast({ title: '操作失败', icon: 'none' });
            }
        });
    },
    onSignup() {
        wx.requestSubscribeMessage({
            tmplIds: ['DEMO_TEMPLATE_ID_EVENT'],
            success: () => { wx.showToast({ title: '报名成功', icon: 'none' }); },
            fail: () => { wx.showToast({ title: '操作失败', icon: 'none' }); }
        });
    },
    onDetail() {
        wx.showToast({ title: '详情页开发中', icon: 'none' });
    }
});

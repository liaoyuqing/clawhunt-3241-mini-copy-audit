"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../../../utils/i18n");
Page({
    data: {
        guest: false,
        tx: {},
        items: []
    },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tx: {
                tip: (0, i18n_1.t)('subscribe.tip'),
                note: (0, i18n_1.t)('subscribe.note'),
                confirm: (0, i18n_1.t)('subscribe.action.confirm'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            },
            items: [
                { key: 'event', label: (0, i18n_1.t)('subscribe.item.event'), on: true },
                { key: 'match', label: (0, i18n_1.t)('subscribe.item.match'), on: true },
                { key: 'opportunity', label: (0, i18n_1.t)('subscribe.item.opportunity'), on: false }
            ]
        });
    },
    onSwitch(e) {
        const key = e.currentTarget.dataset.key;
        const items = this.data.items.map((it) => {
            if (it.key === key) {
                it.on = e.detail.value;
            }
            return it;
        });
        this.setData({ items });
    },
    onConfirm() {
        wx.requestSubscribeMessage({
            tmplIds: ['DEMO_TEMPLATE_ID_EVENT', 'DEMO_TEMPLATE_ID_MATCH'],
            success: () => { wx.showToast({ title: '设置已保存', icon: 'none' }); },
            fail: () => { wx.showToast({ title: '操作失败', icon: 'none' }); }
        });
    }
});

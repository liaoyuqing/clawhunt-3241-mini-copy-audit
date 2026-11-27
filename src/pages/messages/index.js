"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: { guest: false, tx: {}, tabs: [], tab: 0, list: [] },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tabs: [(0, i18n_1.t)('messages.tab.system'), (0, i18n_1.t)('messages.tab.opportunity'), (0, i18n_1.t)('messages.tab.todo')],
            tx: {
                unread: (0, i18n_1.t)('messages.unread', { n: 3 }),
                readAll: (0, i18n_1.t)('messages.action.readall'),
                empty: (0, i18n_1.t)('messages.empty'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        (0, index_1.getMessages)(options.scenario || '').then((res) => {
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
    onReadAll() {
        wx.showToast({ title: '已全部标为已读', icon: 'none' });
    }
});

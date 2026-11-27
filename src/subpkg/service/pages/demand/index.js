"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../../../utils/i18n");
const index_1 = require("../../../../api/index");
Page({
    data: { item: {}, tx: {} },
    onLoad(options) {
        this.setData({
            tx: {
                status: (0, i18n_1.t)('demand.status'),
                owner: (0, i18n_1.t)('demand.owner'),
                followTitle: (0, i18n_1.t)('demand.follow.title'),
                empty: (0, i18n_1.t)('demand.empty'),
                hint: (0, i18n_1.t)('demand.hint'),
                confirm: (0, i18n_1.t)('demand.action.confirm')
            }
        });
        (0, index_1.getDemand)(options.scenario || '').then((res) => {
            if (res.ok && res.data) {
                this.setData({ item: res.data });
            }
            else {
                wx.showToast({ title: '加载失败', icon: 'none' });
            }
        });
    },
    onConfirm() {
        wx.showToast({ title: '已关注该需求', icon: 'none' });
    }
});

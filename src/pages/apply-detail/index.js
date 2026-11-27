"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: {
        guest: false,
        tx: {},
        item: {},
        steps: []
    },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tx: {
                tip: (0, i18n_1.t)('applyDetail.tip'),
                submit: (0, i18n_1.t)('applyDetail.action.submit'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            },
            steps: [
                (0, i18n_1.t)('applyDetail.step.submit'),
                (0, i18n_1.t)('applyDetail.step.pool'),
                (0, i18n_1.t)('applyDetail.step.opportunity'),
                (0, i18n_1.t)('applyDetail.step.sop')
            ]
        });
        (0, index_1.getApplicationDetail)(options.id || 'a1').then((res) => {
            if (res.ok && res.data) {
                this.setData({ item: res.data });
            }
            else {
                wx.showToast({ title: (0, i18n_1.t)('applyDetail.error'), icon: 'none' });
            }
        });
    },
    onSubmit() {
        wx.showToast({ title: (0, i18n_1.t)('common.error.system'), icon: 'none' });
    }
});

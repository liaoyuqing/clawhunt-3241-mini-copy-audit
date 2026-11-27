"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../../../utils/i18n");
Page({
    data: { descLen: 0, tx: {} },
    onLoad(options) {
        this.setData({
            tx: {
                fieldTitle: (0, i18n_1.t)('consult.field.title'),
                fieldDesc: (0, i18n_1.t)('consult.field.desc'),
                placeholder: (0, i18n_1.t)('consult.placeholder.desc'),
                tipPool: (0, i18n_1.t)('consult.tip.pool'),
                sla: (0, i18n_1.t)('consult.sla'),
                submit: (0, i18n_1.t)('consult.action.submit')
            }
        });
    },
    onTitle() { },
    onDesc(e) {
        this.setData({ descLen: ((e.detail && e.detail.value) || '').length });
    },
    onSubmit() {
        wx.showToast({ title: (0, i18n_1.t)('consult.error'), icon: 'none' });
    }
});

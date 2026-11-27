"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../../../utils/i18n");
const index_1 = require("../../../../api/index");
Page({
    data: { data: {}, guest: false, tx: {} },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tx: {
                tip: (0, i18n_1.t)('company.tip'),
                name: (0, i18n_1.t)('company.field.name'),
                industry: (0, i18n_1.t)('company.field.industry'),
                scale: (0, i18n_1.t)('company.field.scale'),
                tags: (0, i18n_1.t)('company.field.tags'),
                save: (0, i18n_1.t)('company.action.save'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
        (0, index_1.getCompany)().then((res) => {
            if (res.ok && res.data) {
                this.setData({ data: res.data });
            }
        });
    },
    onIndustry() { },
    onScale() { },
    onAddTag() { wx.showToast({ title: '标签库加载失败', icon: 'none' }); },
    onSave() { wx.showToast({ title: (0, i18n_1.t)('company.error.save'), icon: 'none' }); }
});

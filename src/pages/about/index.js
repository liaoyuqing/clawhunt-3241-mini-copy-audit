"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
Page({
    data: { tx: {} },
    onLoad() {
        this.setData({
            tx: {
                version: (0, i18n_1.t)('about.version'),
                slogan: (0, i18n_1.t)('about.slogan'),
                desc: (0, i18n_1.t)('about.desc'),
                contact: (0, i18n_1.t)('about.contact'),
                privacy: (0, i18n_1.t)('about.privacy'),
                terms: (0, i18n_1.t)('about.terms')
            }
        });
    },
    onPrivacy() { wx.navigateTo({ url: '/subpkg/me/pages/agreement/index' }); },
    onTerms() { wx.showToast({ title: '用户协议页面建设中', icon: 'none' }); }
});

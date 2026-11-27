"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
Page({
    data: { subscribed: false, guest: false, tx: {} },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            tx: {
                notice: (0, i18n_1.t)('settings.notice'),
                phoneTitle: (0, i18n_1.t)('settings.phone.title'),
                phoneDesc: (0, i18n_1.t)('settings.phone.desc'),
                subTitle: (0, i18n_1.t)('settings.subscribe.title'),
                subDesc: (0, i18n_1.t)('settings.subscribe.desc'),
                confirm: (0, i18n_1.t)('settings.subscribe.action'),
                privacyTitle: (0, i18n_1.t)('settings.privacy.title'),
                guestTip: (0, i18n_1.t)('common.guest.tip')
            }
        });
    },
    onPhone() {
        wx.getPhoneNumber({
            success: () => { wx.showToast({ title: '已授权', icon: 'none' }); },
            fail: () => { wx.showToast({ title: (0, i18n_1.t)('settings.error'), icon: 'none' }); }
        });
    },
    onSwitch(e) {
        const on = e.detail.value;
        this.setData({ subscribed: on });
        if (on) {
            wx.showToast({ title: '订阅已开启', icon: 'none' });
        }
        else {
            wx.showToast({ title: '订阅已关闭', icon: 'none' });
        }
    },
    onPrivacy() { wx.navigateTo({ url: '/subpkg/me/pages/agreement/index' }); },
    onAbout() { wx.navigateTo({ url: '/pages/about/index' }); }
});

"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: {
        guest: false,
        tx: {},
        user: { name: '', company: '' },
        stats: { health: 0, activity: 0, applies: 0 },
        menu: []
    },
    onLoad(options) {
        const guest = options.guest === '1';
        this.setData({
            guest,
            user: { name: '张明', company: '启明智造有限公司' },
            tx: {
                guest: (0, i18n_1.t)('profile.guest'),
                guestAction: (0, i18n_1.t)('profile.guest.action'),
                health: (0, i18n_1.t)('profile.kpi.health'),
                activity: (0, i18n_1.t)('profile.kpi.activity'),
                applies: (0, i18n_1.t)('profile.kpi.apply')
            },
            menu: [
                { key: 'leads', label: (0, i18n_1.t)('profile.menu.leads') },
                { key: 'follow', label: (0, i18n_1.t)('profile.menu.follow') },
                { key: 'tags', label: (0, i18n_1.t)('profile.menu.tags') },
                { key: 'company', label: (0, i18n_1.t)('profile.menu.company') },
                { key: 'settings', label: (0, i18n_1.t)('profile.menu.settings') },
                { key: 'about', label: (0, i18n_1.t)('profile.menu.about') }
            ]
        });
        if (!guest) {
            (0, index_1.getProfile)(options.scenario || '').then((res) => {
                if (res.ok && res.data) {
                    this.setData({ stats: res.data });
                }
                else {
                    wx.showToast({ title: '加载失败', icon: 'none' });
                }
            });
        }
    },
    onMenu(e) {
        const key = e.currentTarget.dataset.key;
        if (key === 'company') {
            wx.navigateTo({ url: '/subpkg/me/pages/company/index' });
        }
        else if (key === 'settings') {
            wx.navigateTo({ url: '/pages/settings/index' });
        }
        else if (key === 'about') {
            wx.navigateTo({ url: '/pages/about/index' });
        }
        else {
            wx.showToast({ title: '功能建设中', icon: 'none' });
        }
    },
    onLogin() {
        wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
    }
});

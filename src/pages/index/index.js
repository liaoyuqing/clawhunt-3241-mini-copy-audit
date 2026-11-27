"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../utils/i18n");
const index_1 = require("../../api/index");
Page({
    data: {
        guest: false,
        tx: {},
        user: { company: '', role: '' },
        todoCount: 0,
        todos: []
    },
    onLoad(options) {
        const guest = options.guest === '1';
        const scenario = options.scenario || '';
        this.setData({
            guest,
            user: { company: '启明智造有限公司', role: '企业会员' },
            tx: {
                greeting: guest ? (0, i18n_1.t)('index.guest.greeting') : (0, i18n_1.t)('index.greeting'),
                guestTip: (0, i18n_1.t)('common.guest.tip'),
                login: '微信登录',
                notice: (0, i18n_1.t)('index.notice'),
                searchPlaceholder: (0, i18n_1.t)('index.search.placeholder'),
                qDirectory: (0, i18n_1.t)('index.quick.directory'),
                qMatch: (0, i18n_1.t)('index.quick.match'),
                qEvents: (0, i18n_1.t)('index.quick.events'),
                qLeads: (0, i18n_1.t)('index.quick.leads'),
                kHealth: (0, i18n_1.t)('index.kpi.health'),
                kConversion: (0, i18n_1.t)('index.kpi.conversion'),
                todoTitle: (0, i18n_1.t)('index.todo.title'),
                todoEmpty: (0, i18n_1.t)('index.todo.empty'),
                cta: (0, i18n_1.t)('index.cta.primary'),
                bannerTitle: (0, i18n_1.t)('index.banner.title'),
                bannerDesc: (0, i18n_1.t)('index.banner.desc')
            },
            todos: [
                { id: 't1', title: '填写 2 条跟进记录', time: '今天' },
                { id: 't2', title: '确认活动报名信息', time: '明天' }
            ]
        });
        (0, index_1.getIndexData)(scenario).then((res) => {
            if (res.ok && res.data) {
                this.setData({ todoCount: res.data.todoCount });
            }
            else {
                wx.showToast({ title: (0, i18n_1.t)('common.error.generic'), icon: 'none' });
            }
        });
    },
    onPrimary() {
        wx.showToast({ title: '功能建设中', icon: 'none' });
    },
    onLogin() {
        wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
    },
    onSearch(e) {
        const kw = (e.detail && e.detail.value) || '';
        wx.navigateTo({ url: '/pages/directory/index?keyword=' + kw });
    },
    goDirectory() { wx.switchTab({ url: '/pages/directory/index' }); },
    goMatch() { wx.navigateTo({ url: '/pages/match/index' }); },
    goEvents() { wx.navigateTo({ url: '/pages/events/index' }); },
    goApply() { wx.navigateTo({ url: '/pages/apply/index' }); }
});

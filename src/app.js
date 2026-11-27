"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("./utils/i18n");
App({
    globalData: {
        // 走查用桩：不接真实后端，所有会员数据均为虚构测试数据。
        apiBase: 'https://example.invalid/api/mini',
        useMock: true,
        memberName: '张明'
    },
    onLaunch() {
        (0, i18n_1.loadLocales)();
        console.log('[app] launched, useMock=' + this.globalData.useMock);
    }
});

"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
const i18n_1 = require("../../../../utils/i18n");
Page({
    data: { tx: {} },
    onLoad() {
        this.setData({
            tx: {
                title: (0, i18n_1.t)('agreement.title'),
                p1: (0, i18n_1.t)('agreement.p1'),
                p2: (0, i18n_1.t)('agreement.p2'),
                p3: (0, i18n_1.t)('agreement.p3'),
                p4: (0, i18n_1.t)('agreement.p4'),
                p5: (0, i18n_1.t)('agreement.p5'),
                agree: (0, i18n_1.t)('agreement.action.agree')
            }
        });
    },
    onAgree() {
        wx.navigateBack({ delta: 1 });
    }
});

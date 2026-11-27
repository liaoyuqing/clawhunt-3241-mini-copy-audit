import { t } from '../../../../utils/i18n';

Page({
  data: { tx: {} as any },
  onLoad() {
    this.setData({
      tx: {
        title: t('agreement.title'),
        p1: t('agreement.p1'),
        p2: t('agreement.p2'),
        p3: t('agreement.p3'),
        p4: t('agreement.p4'),
        p5: t('agreement.p5'),
        agree: t('agreement.action.agree')
      }
    });
  },
  onAgree() {
    wx.navigateBack({ delta: 1 });
  }
});

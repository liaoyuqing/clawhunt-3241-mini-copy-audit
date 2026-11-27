import { t } from '../../../../utils/i18n';

Page({
  data: { descLen: 0, tx: {} as any },
  onLoad(options: any) {
    this.setData({
      tx: {
        fieldTitle: t('consult.field.title'),
        fieldDesc: t('consult.field.desc'),
        placeholder: t('consult.placeholder.desc'),
        tipPool: t('consult.tip.pool'),
        sla: t('consult.sla'),
        submit: t('consult.action.submit')
      }
    });
  },
  onTitle() {},
  onDesc(e: any) {
    this.setData({ descLen: ((e.detail && e.detail.value) || '').length });
  },
  onSubmit() {
    wx.showToast({ title: t('consult.error'), icon: 'none' });
  }
});

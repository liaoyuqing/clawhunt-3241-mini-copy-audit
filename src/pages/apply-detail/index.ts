import { t } from '../../utils/i18n';
import { getApplicationDetail } from '../../api/index';

Page({
  data: {
    guest: false,
    tx: {} as any,
    item: {} as any,
    steps: [] as string[]
  },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tx: {
        tip: t('applyDetail.tip'),
        submit: t('applyDetail.action.submit'),
        guestTip: t('common.guest.tip')
      },
      steps: [
        t('applyDetail.step.submit'),
        t('applyDetail.step.pool'),
        t('applyDetail.step.opportunity'),
        t('applyDetail.step.sop')
      ]
    });
    getApplicationDetail(options.id || 'a1').then((res) => {
      if (res.ok && res.data) {
        this.setData({ item: res.data });
      } else {
        wx.showToast({ title: t('applyDetail.error'), icon: 'none' });
      }
    });
  },
  onSubmit() {
    wx.showToast({ title: t('common.error.system'), icon: 'none' });
  }
});

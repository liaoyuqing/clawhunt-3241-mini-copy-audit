import { t } from '../../../../utils/i18n';
import { getDemand } from '../../../../api/index';

Page({
  data: { item: {} as any, tx: {} as any },
  onLoad(options: any) {
    this.setData({
      tx: {
        status: t('demand.status'),
        owner: t('demand.owner'),
        followTitle: t('demand.follow.title'),
        empty: t('demand.empty'),
        hint: t('demand.hint'),
        confirm: t('demand.action.confirm')
      }
    });
    getDemand(options.scenario || '').then((res) => {
      if (res.ok && res.data) {
        this.setData({ item: res.data });
      } else {
        wx.showToast({ title: '加载失败', icon: 'none' });
      }
    });
  },
  onConfirm() {
    wx.showToast({ title: '已关注该需求', icon: 'none' });
  }
});

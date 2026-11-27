import { t } from '../../utils/i18n';
import { getEvents } from '../../api/index';

Page({
  data: { guest: false, tx: {} as any, list: [] as any[] },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tx: {
        hot: t('events.hot'),
        signup: t('events.action.signup'),
        empty: t('events.empty'),
        detail: t('events.detail'),
        subscribeTip: t('events.subscribe.tip'),
        guestTip: t('common.guest.tip')
      }
    });
    getEvents(options.scenario || '').then((res) => {
      if (res.ok && res.data) {
        this.setData({ list: res.data });
      } else {
        wx.showToast({ title: '操作失败', icon: 'none' });
      }
    });
  },
  onSignup() {
    wx.requestSubscribeMessage({
      tmplIds: ['DEMO_TEMPLATE_ID_EVENT'],
      success: () => { wx.showToast({ title: '报名成功', icon: 'none' }); },
      fail: () => { wx.showToast({ title: '操作失败', icon: 'none' }); }
    });
  },
  onDetail() {
    wx.showToast({ title: '详情页开发中', icon: 'none' });
  }
});

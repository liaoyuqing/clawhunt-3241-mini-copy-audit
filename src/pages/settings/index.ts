import { t } from '../../utils/i18n';

Page({
  data: { subscribed: false, guest: false, tx: {} as any },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tx: {
        notice: t('settings.notice'),
        phoneTitle: t('settings.phone.title'),
        phoneDesc: t('settings.phone.desc'),
        subTitle: t('settings.subscribe.title'),
        subDesc: t('settings.subscribe.desc'),
        confirm: t('settings.subscribe.action'),
        privacyTitle: t('settings.privacy.title'),
        guestTip: t('common.guest.tip')
      }
    });
  },
  onPhone() {
    wx.getPhoneNumber({
      success: () => { wx.showToast({ title: '已授权', icon: 'none' }); },
      fail: () => { wx.showToast({ title: t('settings.error'), icon: 'none' }); }
    });
  },
  onSwitch(e: any) {
    const on = e.detail.value;
    this.setData({ subscribed: on });
    if (on) {
      wx.showToast({ title: '订阅已开启', icon: 'none' });
    } else {
      wx.showToast({ title: '订阅已关闭', icon: 'none' });
    }
  },
  onPrivacy() { wx.navigateTo({ url: '/subpkg/me/pages/agreement/index' }); },
  onAbout() { wx.navigateTo({ url: '/pages/about/index' }); }
});

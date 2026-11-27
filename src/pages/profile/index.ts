import { t } from '../../utils/i18n';
import { getProfile } from '../../api/index';

Page({
  data: {
    guest: false,
    tx: {} as any,
    user: { name: '', company: '' },
    stats: { health: 0, activity: 0, applies: 0 },
    menu: [] as any[]
  },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      user: { name: '张明', company: '启明智造有限公司' },
      tx: {
        guest: t('profile.guest'),
        guestAction: t('profile.guest.action'),
        health: t('profile.kpi.health'),
        activity: t('profile.kpi.activity'),
        applies: t('profile.kpi.apply')
      },
      menu: [
        { key: 'leads', label: t('profile.menu.leads') },
        { key: 'follow', label: t('profile.menu.follow') },
        { key: 'tags', label: t('profile.menu.tags') },
        { key: 'company', label: t('profile.menu.company') },
        { key: 'settings', label: t('profile.menu.settings') },
        { key: 'about', label: t('profile.menu.about') }
      ]
    });
    if (!guest) {
      getProfile(options.scenario || '').then((res) => {
        if (res.ok && res.data) {
          this.setData({ stats: res.data });
        } else {
          wx.showToast({ title: '加载失败', icon: 'none' });
        }
      });
    }
  },
  onMenu(e: any) {
    const key = e.currentTarget.dataset.key;
    if (key === 'company') { wx.navigateTo({ url: '/subpkg/me/pages/company/index' }); }
    else if (key === 'settings') { wx.navigateTo({ url: '/pages/settings/index' }); }
    else if (key === 'about') { wx.navigateTo({ url: '/pages/about/index' }); }
    else { wx.showToast({ title: '功能建设中', icon: 'none' }); }
  },
  onLogin() {
    wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
  }
});

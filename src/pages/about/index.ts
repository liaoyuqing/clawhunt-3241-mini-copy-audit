import { t } from '../../utils/i18n';

Page({
  data: { tx: {} as any },
  onLoad() {
    this.setData({
      tx: {
        version: t('about.version'),
        slogan: t('about.slogan'),
        desc: t('about.desc'),
        contact: t('about.contact'),
        privacy: t('about.privacy'),
        terms: t('about.terms')
      }
    });
  },
  onPrivacy() { wx.navigateTo({ url: '/subpkg/me/pages/agreement/index' }); },
  onTerms() { wx.showToast({ title: '用户协议页面建设中', icon: 'none' }); }
});

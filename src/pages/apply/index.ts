import { t } from '../../utils/i18n';
import { getApplications } from '../../api/index';

const ALL = '全部';

Page({
  data: {
    guest: false,
    tx: {} as any,
    tabs: [] as string[],
    tab: 0,
    list: [] as any[]
  },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tabs: [t('apply.tab.all'), t('apply.tab.doing'), t('apply.tab.done')],
      tx: {
        follow: t('apply.item.follow'),
        action: t('apply.item.action'),
        empty: t('apply.empty'),
        tip: t('apply.tip'),
        cta: t('apply.cta'),
        guestTip: t('common.guest.tip')
      }
    });
    getApplications(options.scenario || '').then((res) => {
      if (res.ok && res.data) {
        this.setData({ list: res.data });
      } else {
        wx.showToast({ title: '操作失败', icon: 'none' });
      }
    });
  },
  onTab(e: any) {
    this.setData({ tab: Number(e.currentTarget.dataset.i) });
  },
  onDetail(e: any) {
    wx.navigateTo({ url: '/pages/apply-detail/index?id=' + e.currentTarget.dataset.id });
  },
  onNudge() {
    wx.showToast({ title: '已提醒顾问', icon: 'none' });
  },
  onNew() {
    wx.navigateTo({ url: '/subpkg/service/pages/consult/index' });
  },
  onLogin() {
    wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
  }
});

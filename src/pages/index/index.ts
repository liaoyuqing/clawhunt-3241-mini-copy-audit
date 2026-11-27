import { t } from '../../utils/i18n';
import { getIndexData } from '../../api/index';

Page({
  data: {
    guest: false,
    tx: {} as any,
    user: { company: '', role: '' },
    todoCount: 0,
    todos: [] as any[]
  },
  onLoad(options: any) {
    const guest = options.guest === '1';
    const scenario = options.scenario || '';
    this.setData({
      guest,
      user: { company: '启明智造有限公司', role: '企业会员' },
      tx: {
        greeting: guest ? t('index.guest.greeting') : t('index.greeting'),
        guestTip: t('common.guest.tip'),
        login: '微信登录',
        notice: t('index.notice'),
        searchPlaceholder: t('index.search.placeholder'),
        qDirectory: t('index.quick.directory'),
        qMatch: t('index.quick.match'),
        qEvents: t('index.quick.events'),
        qLeads: t('index.quick.leads'),
        kHealth: t('index.kpi.health'),
        kConversion: t('index.kpi.conversion'),
        todoTitle: t('index.todo.title'),
        todoEmpty: t('index.todo.empty'),
        cta: t('index.cta.primary'),
        bannerTitle: t('index.banner.title'),
        bannerDesc: t('index.banner.desc')
      },
      todos: [
        { id: 't1', title: '填写 2 条跟进记录', time: '今天' },
        { id: 't2', title: '确认活动报名信息', time: '明天' }
      ]
    });
    getIndexData(scenario).then((res) => {
      if (res.ok && res.data) {
        this.setData({ todoCount: (res.data as any).todoCount });
      } else {
        wx.showToast({ title: t('common.error.generic'), icon: 'none' });
      }
    });
  },
  onPrimary() {
    wx.showToast({ title: '功能建设中', icon: 'none' });
  },
  onLogin() {
    wx.showToast({ title: '请在小程序内授权登录', icon: 'none' });
  },
  onSearch(e: any) {
    const kw = (e.detail && e.detail.value) || '';
    wx.navigateTo({ url: '/pages/directory/index?keyword=' + kw });
  },
  goDirectory() { wx.switchTab({ url: '/pages/directory/index' }); },
  goMatch() { wx.navigateTo({ url: '/pages/match/index' }); },
  goEvents() { wx.navigateTo({ url: '/pages/events/index' }); },
  goApply() { wx.navigateTo({ url: '/pages/apply/index' }); }
});

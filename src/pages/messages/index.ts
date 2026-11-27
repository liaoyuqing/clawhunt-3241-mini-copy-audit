import { t } from '../../utils/i18n';
import { getMessages } from '../../api/index';

Page({
  data: { guest: false, tx: {} as any, tabs: [] as string[], tab: 0, list: [] as any[] },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tabs: [t('messages.tab.system'), t('messages.tab.opportunity'), t('messages.tab.todo')],
      tx: {
        unread: t('messages.unread', { n: 3 }),
        readAll: t('messages.action.readall'),
        empty: t('messages.empty'),
        guestTip: t('common.guest.tip')
      }
    });
    getMessages(options.scenario || '').then((res) => {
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
  onReadAll() {
    wx.showToast({ title: '已全部标为已读', icon: 'none' });
  }
});

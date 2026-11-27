import { t } from '../../../../utils/i18n';

Page({
  data: {
    guest: false,
    tx: {} as any,
    items: [] as any[]
  },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tx: {
        tip: t('subscribe.tip'),
        note: t('subscribe.note'),
        confirm: t('subscribe.action.confirm'),
        guestTip: t('common.guest.tip')
      },
      items: [
        { key: 'event', label: t('subscribe.item.event'), on: true },
        { key: 'match', label: t('subscribe.item.match'), on: true },
        { key: 'opportunity', label: t('subscribe.item.opportunity'), on: false }
      ]
    });
  },
  onSwitch(e: any) {
    const key = e.currentTarget.dataset.key;
    const items = this.data.items.map((it: any) => {
      if (it.key === key) { it.on = e.detail.value; }
      return it;
    });
    this.setData({ items });
  },
  onConfirm() {
    wx.requestSubscribeMessage({
      tmplIds: ['DEMO_TEMPLATE_ID_EVENT', 'DEMO_TEMPLATE_ID_MATCH'],
      success: () => { wx.showToast({ title: '设置已保存', icon: 'none' }); },
      fail: () => { wx.showToast({ title: '操作失败', icon: 'none' }); }
    });
  }
});

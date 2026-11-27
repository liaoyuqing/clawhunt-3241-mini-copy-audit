import { t } from '../../utils/i18n';
import { getEnterprises } from '../../api/index';

Page({
  data: {
    tx: {} as any,
    filters: [] as string[],
    list: [] as any[],
    keyword: '',
    guest: false
  },
  onLoad(options: any) {
    const keyword = options.keyword || '';
    this.setData({
      guest: options.guest === '1',
      keyword,
      filters: [t('directory.filter.industry'), t('directory.filter.region'), t('directory.filter.tags')],
      tx: {
        count: t('directory.count', { n: 6 }),
        score: t('directory.score'),
        action: t('directory.card.action'),
        empty: t('directory.empty'),
        tip: t('directory.tip.mixed'),
        guestTip: t('common.guest.tip')
      }
    });
    getEnterprises(keyword).then((res) => {
      if (res.ok && res.data) {
        this.setData({ list: res.data });
      } else {
        wx.showToast({ title: '加载失败', icon: 'none' });
      }
    });
  },
  onAction() {
    wx.showModal({
      title: '提示',
      content: '企业联系方式需提交对接申请后查看',
      showCancel: false
    });
  }
});

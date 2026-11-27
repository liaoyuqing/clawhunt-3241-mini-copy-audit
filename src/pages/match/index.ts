import { t } from '../../utils/i18n';
import { getMatches } from '../../api/index';

Page({
  data: {
    guest: false,
    tx: {} as any,
    list: [] as any[]
  },
  onLoad(options: any) {
    this.setData({
      guest: options.guest === '1',
      tx: {
        title: t('match.title'),
        subtitle: t('match.subtitle'),
        apply: t('match.apply'),
        empty: t('match.empty'),
        refresh: t('match.refresh'),
        tip: t('match.tip'),
        guestTip: t('common.guest.tip')
      }
    });
    this.load(options.scenario || '');
  },
  load(scenario: string) {
    getMatches(scenario).then((res) => {
      if (res.ok && res.data) {
        const list = (res.data as any[]).map((it) => {
          it.scoreText = t('match.score', { n: it.score });
          return it;
        });
        this.setData({ list });
      } else {
        wx.showToast({ title: '操作失败', icon: 'none' });
      }
    });
  },
  onApply() {
    wx.showToast({ title: '申请已提交', icon: 'none' });
  },
  onRefresh() {
    this.load('');
  }
});

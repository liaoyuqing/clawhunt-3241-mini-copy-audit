import { t } from '../../../../utils/i18n';
import { getCompany } from '../../../../api/index';

Page({
  data: { data: {} as any, guest: false, tx: {} as any },
  onLoad(options: any) {
    const guest = options.guest === '1';
    this.setData({
      guest,
      tx: {
        tip: t('company.tip'),
        name: t('company.field.name'),
        industry: t('company.field.industry'),
        scale: t('company.field.scale'),
        tags: t('company.field.tags'),
        save: t('company.action.save'),
        guestTip: t('common.guest.tip')
      }
    });
    getCompany().then((res) => {
      if (res.ok && res.data) { this.setData({ data: res.data }); }
    });
  },
  onIndustry() {},
  onScale() {},
  onAddTag() { wx.showToast({ title: '标签库加载失败', icon: 'none' }); },
  onSave() { wx.showToast({ title: t('company.error.save'), icon: 'none' }); }
});

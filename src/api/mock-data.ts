// 全部为虚构测试数据，不含任何真实企业或个人信息。
export interface Enterprise { id: string; name: string; industry: string; region: string; score: number; tags: string[]; }
export interface MatchItem { id: string; title: string; from: string; score: number; tags: string[]; }
export interface ApplyItem { id: string; title: string; status: string; date: string; owner: string; }
export interface EventItem { id: string; title: string; date: string; place: string; tag: string; }
export interface MessageItem { id: string; category: string; title: string; time: string; }

export const enterprises: Enterprise[] = [
  { id: 'e1', name: '启明智造有限公司', industry: '智能制造', region: '苏州', score: 82, tags: ['精密加工', '供应链'] },
  { id: 'e2', name: '华澜供应链管理有限公司', industry: '现代物流', region: '上海', score: 76, tags: ['仓储', '跨境'] },
  { id: 'e3', name: '恒益生物科技有限公司', industry: '生物医药', region: '杭州', score: 91, tags: ['研发外包', '洁净厂房'] },
  { id: 'e4', name: '青禾空间设计事务所', industry: '创意设计', region: '南京', score: 68, tags: ['空间设计', '会展'] },
  { id: 'e5', name: '远帆智能装备有限公司', industry: '高端装备', region: '无锡', score: 74, tags: ['自动化', '产线改造'] },
  { id: 'e6', name: '瑞禾新材料有限公司', industry: '新材料', region: '常州', score: 70, tags: ['复合材料'] }
];

export const matches: MatchItem[] = [
  { id: 'm1', title: '寻找 3000㎡ 带起重机的标准厂房', from: '启明智造有限公司', score: 87, tags: ['场地', '制造业'] },
  { id: 'm2', title: '跨境仓储与清关服务需求', from: '华澜供应链管理有限公司', score: 79, tags: ['物流', '跨境'] },
  { id: 'm3', title: '洁净厂房共享与研发外包合作', from: '恒益生物科技有限公司', score: 72, tags: ['生物医药', '研发'] }
];

export const applications: ApplyItem[] = [
  { id: 'a1', title: '入会申请 · 企业会员', status: '线索已分配', date: '2026-11-24', owner: '顾问 林一' },
  { id: 'a2', title: '场地预约 · 三层路演厅', status: '处理中', date: '2026-11-21', owner: '顾问 周敏' },
  { id: 'a3', title: '资源匹配 · 精密加工配套', status: '已完成', date: '2026-11-12', owner: '顾问 林一' }
];

export const events: EventItem[] = [
  { id: 'v1', title: '产业资源对接会 · 智能制造专场', date: '2026-12-05 14:00', place: '合序中心 三层路演厅', tag: '招商专场' },
  { id: 'v2', title: '会员开放日 · 供应链专题', date: '2026-12-12 09:30', place: '合序中心 一层展厅', tag: '会员活动' },
  { id: 'v3', title: '年末会员交流酒会', date: '2026-12-26 18:30', place: '合序中心 顶层', tag: '会员活动' }
];

export const messages: MessageItem[] = [
  { id: 's1', category: '商机提醒', title: '您的申请已进入公海，请尽快跟进', time: '2026-11-25 10:12' },
  { id: 's2', category: '系统通知', title: '会员资料审核通过', time: '2026-11-23 16:40' },
  { id: 's3', category: '待办', title: '本周有 2 条跟进记录待填写', time: '2026-11-22 09:05' }
];

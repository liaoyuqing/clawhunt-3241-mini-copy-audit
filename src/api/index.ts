import { mockRequest } from './request';
import { enterprises, matches, applications, events, messages } from './mock-data';

export function getIndexData(scenario: string) {
  return mockRequest({ todoCount: scenario === 'empty' ? 0 : 2 }, { fail: scenario === 'error' });
}

export function getEnterprises(keyword: string) {
  const list = keyword
    ? enterprises.filter((e) => e.name.indexOf(keyword) >= 0 || e.industry.indexOf(keyword) >= 0)
    : enterprises;
  return mockRequest(list);
}

export function getMatches(scenario: string) {
  return mockRequest(scenario === 'empty' ? [] : matches, { fail: scenario === 'error' });
}

export function getApplications(scenario: string) {
  return mockRequest(scenario === 'empty' ? [] : applications);
}

export function getApplicationDetail(id: string) {
  const item = applications.filter((a) => a.id === id)[0] || applications[0];
  return mockRequest(item);
}

export function getEvents(scenario: string) {
  return mockRequest(scenario === 'empty' ? [] : events);
}

export function getMessages(scenario: string) {
  return mockRequest(scenario === 'empty' ? [] : messages);
}

export function getProfile(scenario: string) {
  return mockRequest({ health: 82, activity: 4.6, applies: 3, todo: scenario === 'empty' ? 0 : 2 });
}

export function getCompany() {
  return mockRequest({
    name: '启明智造有限公司',
    industry: '智能制造',
    scale: '100-299 人',
    completeness: 78,
    tags: ['精密加工', '供应链', '产线改造']
  });
}

export function getDemand(scenario: string) {
  return mockRequest({
    title: '寻找 3000㎡ 带起重机的标准厂房',
    owner: '顾问 林一',
    follows: scenario === 'empty' ? [] : ['2026-11-24 已电话沟通场地需求', '2026-11-25 已发送 3 个候选场地']
  });
}

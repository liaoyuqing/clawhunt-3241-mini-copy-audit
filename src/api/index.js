"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.getIndexData = getIndexData;
exports.getEnterprises = getEnterprises;
exports.getMatches = getMatches;
exports.getApplications = getApplications;
exports.getApplicationDetail = getApplicationDetail;
exports.getEvents = getEvents;
exports.getMessages = getMessages;
exports.getProfile = getProfile;
exports.getCompany = getCompany;
exports.getDemand = getDemand;
const request_1 = require("./request");
const mock_data_1 = require("./mock-data");
function getIndexData(scenario) {
    return (0, request_1.mockRequest)({ todoCount: scenario === 'empty' ? 0 : 2 }, { fail: scenario === 'error' });
}
function getEnterprises(keyword) {
    const list = keyword
        ? mock_data_1.enterprises.filter((e) => e.name.indexOf(keyword) >= 0 || e.industry.indexOf(keyword) >= 0)
        : mock_data_1.enterprises;
    return (0, request_1.mockRequest)(list);
}
function getMatches(scenario) {
    return (0, request_1.mockRequest)(scenario === 'empty' ? [] : mock_data_1.matches, { fail: scenario === 'error' });
}
function getApplications(scenario) {
    return (0, request_1.mockRequest)(scenario === 'empty' ? [] : mock_data_1.applications);
}
function getApplicationDetail(id) {
    const item = mock_data_1.applications.filter((a) => a.id === id)[0] || mock_data_1.applications[0];
    return (0, request_1.mockRequest)(item);
}
function getEvents(scenario) {
    return (0, request_1.mockRequest)(scenario === 'empty' ? [] : mock_data_1.events);
}
function getMessages(scenario) {
    return (0, request_1.mockRequest)(scenario === 'empty' ? [] : mock_data_1.messages);
}
function getProfile(scenario) {
    return (0, request_1.mockRequest)({ health: 82, activity: 4.6, applies: 3, todo: scenario === 'empty' ? 0 : 2 });
}
function getCompany() {
    return (0, request_1.mockRequest)({
        name: '启明智造有限公司',
        industry: '智能制造',
        scale: '100-299 人',
        completeness: 78,
        tags: ['精密加工', '供应链', '产线改造']
    });
}
function getDemand(scenario) {
    return (0, request_1.mockRequest)({
        title: '寻找 3000㎡ 带起重机的标准厂房',
        owner: '顾问 林一',
        follows: scenario === 'empty' ? [] : ['2026-11-24 已电话沟通场地需求', '2026-11-25 已发送 3 个候选场地']
    });
}

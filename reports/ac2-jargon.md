# AC2 · 内部术语排查报告

> 生成方式：`python scripts/build_reports.py`，词表来自 `docs/backend-vocabulary.md`，检索对象是**全量词条**（不只已走查页面）。

## 结论

内部词表登记 **20** 个词（模拟 S3/S2 后台的模块名、看板指标名与列表名），在小程序全量 **223** 条文案中命中 **16** 个词、**38** 处；
命中页面 **14** 个。每个词都给了会员视角问题、处理方式与替换建议，其中 2 个词标为需产品确认。

## 逐词命中

| # | 内部词 | 后台出处（模拟） | 命中页面 | 命中次数 | 上下文原文 | 处理方式 | 是否需产品确认 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 线索 | 工作台「我的线索」列表、CRM 商机页 | pages/apply/index、pages/index/index、pages/profile/index | 3 | 我的线索（pages/index/index）<br>我的线索（pages/profile/index）<br>线索已分配（pages/apply/index） | 直接替换 | 否 |
| 2 | 公海 | CRM 客户池「公海」页签 | (共享模块)、pages/apply-detail/index、pages/index/index、pages/messages/index | 4 | 公海名单已更新，请尽快认领！（pages/index/index）<br>已进入公海（pages/apply-detail/index）<br>您的申请已进入公海，请尽快跟进（(共享模块)）<br>您的申请已进入公海，请尽快跟进（pages/messages/index） | 删除该词 | 否 |
| 3 | 漏斗 | 驾驶舱「商机漏斗」图表 | pages/match/index | 1 | 系统根据商机漏斗为你推荐（pages/match/index） | 删除该词 | 否 |
| 4 | 健康分 | 会员画像卡「健康分」 | pages/index/index、pages/profile/index | 2 | 健康分（pages/index/index）<br>健康分（pages/profile/index） | 直接替换 | 否 |
| 5 | 北极星 | 驾驶舱「北极星指标」 | pages/about/index、pages/match/index | 2 | 匹配度 {n}%（北极星指标加权）（pages/match/index）<br>我们的北极星：让每一次连接都发生（pages/about/index） | 删除该词 | 否 |
| 6 | 转化率 | 驾驶舱 / 商机看板 | pages/index/index | 1 | 本月转化率（pages/index/index） | 删除该词 | 否 |
| 7 | SOP | 知识库「SOP 工作台」 | pages/apply-detail/index | 1 | SOP 第 3 步：电话回访（pages/apply-detail/index） | 直接替换 | 否 |
| 8 | 待办池 | 工作台「待办池」 | pages/index/index | 1 | 待办池（pages/index/index） | 直接替换 | 否 |
| 9 | 资源对接 | 工作台「资源对接」模块 | (共享模块)、subpkg/service/pages/consult/index | 3 | 产业资源对接会 · 智能制造专场（(共享模块)）<br>资源对接咨询（subpkg/service/pages/consult/index） | 直接替换 | 否 |
| 10 | 商机 | 商机流转 / CRM | pages/apply-detail/index、pages/match/index、pages/messages/index、subpkg/me/pages/subscribe/index、subpkg/service/pages/demand/index | 5 | 商机已创建（pages/apply-detail/index）<br>商机提醒（pages/messages/index）<br>商机提醒（subpkg/me/pages/subscribe/index）<br>已分配商机负责人（subpkg/service/pages/demand/index）<br>系统根据商机漏斗为你推荐（pages/match/index） | 删除该词 | 否 |
| 11 | 招商 | 招商业务员工作台 | pages/apply-detail/index、pages/events/index、subpkg/service/pages/consult/index | 3 | …交后需求将进入需求池，由招商专员分配（subpkg/service/pages/consult/index）<br>如需修改，请联系招商专员（pages/apply-detail/index）<br>招商专场（pages/events/index） | 直接替换 | 是 |
| 12 | 跟进记录 | 工作台客户档案 | (共享模块)、pages/apply/index、pages/index/index、pages/profile/index、subpkg/service/pages/demand/index | 5 | 填写 2 条跟进记录（pages/index/index）<br>本周有 2 条跟进记录待填写（(共享模块)）<br>跟进记录（pages/apply/index）<br>跟进记录（pages/profile/index）<br>跟进记录（subpkg/service/pages/demand/index） | 直接替换 | 否 |
| 13 | 活跃度评分 | 会员画像 | pages/directory/index、pages/profile/index | 2 | 活跃度评分（pages/directory/index）<br>活跃度评分（pages/profile/index） | 保留 + 白话解释 | 是 |
| 14 | 标签体系 | 会员标签管理 | pages/directory/index、pages/profile/index、subpkg/me/pages/company/index | 3 | 标签体系（pages/directory/index）<br>标签体系（pages/profile/index）<br>标签体系（subpkg/me/pages/company/index） | 直接替换 | 否 |
| 15 | 需求池 | 需求管理后台 | subpkg/service/pages/consult/index | 1 | 提交后需求将进入需求池，由招商专员分配（subpkg/service/pages/consult/index） | 直接替换 | 否 |
| 18 | 认领 | 公海「认领」操作 | pages/index/index | 1 | 公海名单已更新，请尽快认领！（pages/index/index） | 删除该词 | 否 |

词表内未命中的词（留存备查，说明小程序当前没用到或不含该说法）：私域、触达、打标、沉默客户。

## 替换建议汇总

- **保留 + 白话解释**：1 个词
- **删除该词**：6 个词
- **直接替换**：9 个词

需产品确认的词（业务上可能无法直接替换，需与产品对齐后再改）：
- **招商** — 会员是入驻方，被叫成招商对象，视角错位；建议：入驻咨询
- **活跃度评分** — 评分维度不明，且分数会降低会员被推荐的意愿；建议：保留「活跃度」，补一句「按近 90 天参与活动与对接次数计算」

## 口径

词条级命中：一个内部词出现在一条文案里记 1 次；同一句文案出现在多页则逐页各记 1 次。上下文取命中词前后各 12 字。

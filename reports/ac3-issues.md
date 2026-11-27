# AC3 · 问题清单与替换建议报告

> 生成方式：`python scripts/build_reports.py`；清单本体见 `review/小程序文案问题清单.xlsx` 与 `inventory/issues.csv`。

## 结论

合并同页同文案后共 **83** 条问题，五字段（页面 / 原文案 / 建议文案 / 原因 / 词条键）完整率 **100.0%**；
其中来自硬编码文案（无词条键，给到文件行号）的 **17** 条。每条建议都是可直接替换的成品句，原因写明问题类型。

## 分类与优先级分布

| 分类 | 条数 |
| --- | --- |
| 内部术语 | 34 |
| 错误与空态 | 23 |
| 按钮动词 | 13 |
| 语气一致性 | 6 |
| 授权与订阅 | 3 |
| 标点与符号 | 3 |
| 语气 | 1 |

| 优先级 | 条数 | 含义 |
| --- | --- | --- |
| P1 | 71 | 会员可直接感知的误导或阻断，建议本版修 |
| P2 | 12 | 一致性与体验瑕疵，可随下版收敛 |

## 完整问题清单

| # | 页面 | 原文案 | 建议文案 | 原因 | 词条键 | 分类 | 优先级 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `(共享模块)` | 产业资源对接会 · 智能制造专场 | 产业资源对接会（智能制造专场） | 活动名里的「·」是后台拼接分隔符，且「资源对接」与小程序内「资源匹配」不同名 | `硬编码 src/api/mock-data.ts:30` | 内部术语 | P1 |
| 2 | `(共享模块)` | 您的申请已进入公海，请尽快跟进 | 你的申请正在等待顾问接单，平均 1 个工作日内回复你 | 「公海」是 CRM 内部客户池黑话，会员看到只会以为申请被丢掉了；同时混用「您」 | `硬编码 src/api/mock-data.ts:36` | 内部术语 | P1 |
| 3 | `(共享模块)` | 本周有 2 条跟进记录待填写 | 本周有 2 条沟通记录待补充 | 「跟进记录」是内部动作外露，会员会以为自己被记录在案 | `硬编码 src/api/mock-data.ts:38` | 内部术语 | P1 |
| 4 | `pages/about/index` | 我们的北极星：让每一次连接都发生 | 让每一次对接都有回音 | 「北极星」是内部战略指标词，出现在对外 slogan 里等于把内部会投给会员看 | `about.slogan` | 内部术语 | P1 |
| 5 | `pages/apply-detail/index` | 商机已创建 | 已为你建立对接记录 | 进度步骤写「商机已创建」，是 CRM 后台动作，会员视角下等于没发生 | `applyDetail.step.opportunity` | 内部术语 | P1 |
| 6 | `pages/apply-detail/index` | 已进入公海 | 等待平台为你分配顾问 | 进度步骤直接写「公海」，会员会以为申请被弃置 | `applyDetail.step.pool` | 内部术语 | P1 |
| 7 | `pages/apply-detail/index` | SOP 第 3 步：电话回访 | 第 3 步：顾问电话回访 | 「SOP」是内部作业流程缩写，且「第 3 步」前面缺主语 | `applyDetail.step.sop` | 内部术语 | P1 |
| 8 | `pages/apply-detail/index` | 如需修改，请联系招商专员 | 如需修改，请在「消息」里联系你的顾问 | 「招商专员」是内部岗位名，会员不知道该找谁、在哪找 | `applyDetail.tip` | 内部术语 | P1 |
| 9 | `pages/apply/index` | 跟进记录 | 沟通记录 | 「跟进」是销售侧内部动作，会员看到会以为自己被人盯着催 | `apply.item.follow` | 内部术语 | P1 |
| 10 | `pages/apply/index` | 线索已分配 | 已分配顾问 | 状态文案直接复用后台「线索已分配」的状态名，会员读不懂 | `apply.item.status.lead` | 内部术语 | P1 |
| 11 | `pages/directory/index` | 标签体系 | 会员标签 | 「体系」是后台结构用词，会员只需要知道自己被打上了哪些标签 | `directory.filter.tags` | 内部术语 | P1 |
| 12 | `pages/directory/index` | 活跃度评分 | 活跃度 | 「评分」在会员侧没有可感知的计分规则，且低分会让会员误以为自己被降级 | `directory.score` | 内部术语 | P1 |
| 13 | `pages/events/index` | 招商专场 | 入驻专场 | 会员是入驻方，被叫成「招商」对象，视角错位 | `events.tag.invest` | 内部术语 | P1 |
| 14 | `pages/index/index` | 本月转化率 | 本月对接成功 | 「转化率」是销售考核指标，会员看到会以为自己在被统计业绩 | `index.kpi.conversion` | 内部术语 | P1 |
| 15 | `pages/index/index` | 健康分 | 资料完整度 | 「健康分」听起来像体检分或信用分，会员不知道分怎么来的、扣分会怎样 | `index.kpi.health` | 内部术语 | P1 |
| 16 | `pages/index/index` | 公海名单已更新，请尽快认领！ | 有 3 条新的匹配机会，去看看 | 一句话里塞了「公海」和「认领」两个内部抢单动作，还带命令式感叹号 | `index.notice` | 内部术语 | P1 |
| 17 | `pages/index/index` | 我的线索 | 我的申请 | 「线索」是 CRM 内部对会员申请的叫法，会员不会认为自己的申请叫线索 | `index.quick.leads` | 内部术语 | P1 |
| 18 | `pages/index/index` | 待办池 | 待办事项 | 「池」是内部队列隐喻，会员会以为自己被排在一个待处理池子里 | `index.todo.title` | 内部术语 | P1 |
| 19 | `pages/index/index` | 填写 2 条跟进记录 | 补充 2 条沟通记录 | 按钮与标题同时用「跟进记录」，且「填写」偏后台录入动作 | `硬编码 src/pages/index/index.ts:37` | 内部术语 | P1 |
| 20 | `pages/match/index` | 匹配度 {n}%（北极星指标加权） | 匹配度 {n}% | 括号里写「北极星指标加权」，把内部指标算法直接印在会员面前 | `match.score` | 内部术语 | P1 |
| 21 | `pages/match/index` | 系统根据商机漏斗为你推荐 | 根据你的行业与需求为你推荐 | 「商机漏斗」是内部看板名，出现在推荐说明里等于暴露后台逻辑；同时混用「你」 | `match.subtitle` | 内部术语 | P1 |
| 22 | `pages/messages/index` | 您的申请已进入公海，请尽快跟进 | 你的申请正在等待顾问接单，平均 1 个工作日内回复你 | 「公海」是 CRM 内部客户池黑话，会员看到只会以为申请被丢掉了；同时混用「您」 | `messages.item.pool` | 内部术语 | P1 |
| 23 | `pages/messages/index` | 商机提醒 | 匹配提醒 | 「商机」是销售视角的词，会员不愿意自己被当成商机 | `messages.tab.opportunity` | 内部术语 | P1 |
| 24 | `pages/profile/index` | 活跃度评分 | 活跃度 | 「评分」在会员侧没有可感知的计分规则，且低分会让会员误以为自己被降级 | `profile.kpi.activity` | 内部术语 | P1 |
| 25 | `pages/profile/index` | 健康分 | 资料完整度 | 「健康分」听起来像体检分或信用分，会员不知道分怎么来的、扣分会怎样 | `profile.kpi.health` | 内部术语 | P1 |
| 26 | `pages/profile/index` | 跟进记录 | 沟通记录 | 「跟进」是销售侧内部动作，会员看到会以为自己被人盯着催 | `profile.menu.follow` | 内部术语 | P1 |
| 27 | `pages/profile/index` | 我的线索 | 我的申请 | 「线索」是 CRM 内部对会员申请的叫法，会员不会认为自己的申请叫线索 | `profile.menu.leads` | 内部术语 | P1 |
| 28 | `pages/profile/index` | 标签体系 | 会员标签 | 「体系」是后台结构用词，会员只需要知道自己被打上了哪些标签 | `profile.menu.tags` | 内部术语 | P1 |
| 29 | `subpkg/me/pages/company/index` | 标签体系 | 会员标签 | 「体系」是后台结构用词，会员只需要知道自己被打上了哪些标签 | `company.field.tags` | 内部术语 | P1 |
| 30 | `subpkg/me/pages/subscribe/index` | 商机提醒 | 匹配提醒 | 「商机」是销售视角的词，会员不愿意自己被当成商机 | `subscribe.item.opportunity` | 内部术语 | P1 |
| 31 | `subpkg/service/pages/consult/index` | 提交后需求将进入需求池，由招商专员分配 | 提交后 1 个工作日内，顾问会与你确认需求并开始匹配。 | 「需求池」「招商专员」两个内部词连用，会员既不知道池子是什么，也不知道找谁 | `consult.tip.pool` | 内部术语 | P1 |
| 32 | `subpkg/service/pages/consult/index` | 资源对接咨询 | 发起资源匹配 | 同一功能在小程序里被叫成「资源对接」和「资源匹配」两个名字，此处按主入口统一为「资源匹配」（本页出现 2 次） | `consult.title / 硬编码 src/subpkg/service/pages/consult/index.json:2` | 内部术语 | P1 |
| 33 | `subpkg/service/pages/demand/index` | 跟进记录 | 沟通记录 | 「跟进」是销售侧内部动作，会员看到会以为自己被人盯着催 | `demand.follow.title` | 内部术语 | P1 |
| 34 | `subpkg/service/pages/demand/index` | 已分配商机负责人 | 已分配对接顾问 | 「商机负责人」是 CRM 字段名，会员看不懂这个角色是谁 | `demand.owner` | 内部术语 | P1 |
| 35 | `(全页共用)` | 确定 | 保存修改 | 按钮用「确定」表达，属于语义为空的动作词，用户无法预判点击结果 | `common.action.confirm` | 按钮动词 | P1 |
| 36 | `pages/apply/index` | 微信登录 | 用微信登录 | 按钮缺少动词，读起来像个标签而不是动作 | `硬编码 src/pages/apply/index.wxml:5` | 按钮动词 | P1 |
| 37 | `pages/directory/index` | 操作 | 查看详情 | 按钮只写「操作」，是完全语义为空的按钮，用户必须点进去才知道做什么 | `directory.card.action` | 按钮动词 | P1 |
| 38 | `pages/index/index` | 确定 | 查看匹配结果 | 主行动按钮写「确定」，用户点之前不知道会发生什么；按钮文案应直接说明结果 | `index.cta.primary` | 按钮动词 | P1 |
| 39 | `pages/index/index` | 全部 | 全部待办 | 筛选标签只写「全部」，脱离上下文时用户不知道筛选的是什么对象 | `硬编码 src/pages/index/index.wxml:36` | 按钮动词 | P1 |
| 40 | `pages/messages/index` | 全部已读 | 标记全部为已读 | 「全部已读」既可能是状态也可能是动作，缺动词，用户点了才知道 | `messages.action.readall` | 按钮动词 | P1 |
| 41 | `pages/settings/index` | 确定 | 开启订阅提醒 | 授权页的按钮写「确定」，没有说清开启的是什么，属于语义为空的按钮 | `settings.subscribe.action` | 按钮动词 | P1 |
| 42 | `pages/settings/index` | 关于我们 | 查看关于我们 | 列表项写成名词短语，与同页其他「动宾」条目不一致，且不像可点击项 | `硬编码 src/pages/settings/index.wxml:24` | 按钮动词 | P1 |
| 43 | `subpkg/me/pages/agreement/index` | 我已阅读并同意 | 同意并继续 | 按钮以「我已阅读」开头，实际动作是同意并继续，动词与结果不对应 | `agreement.action.agree` | 按钮动词 | P1 |
| 44 | `subpkg/me/pages/company/index` | + 添加标签 | 添加会员标签 | 符号 + 加名词，缺少动词；且「标签」前面没有限定，与后台「打标」同源 | `硬编码 src/subpkg/me/pages/company/index.wxml:21` | 按钮动词 | P1 |
| 45 | `subpkg/me/pages/subscribe/index` | 确定 | 保存订阅设置 | 订阅设置页的确认按钮写「确定」，与右上角关闭无法区分 | `subscribe.action.confirm` | 按钮动词 | P1 |
| 46 | `subpkg/service/pages/demand/index` | 确定 | 关注这条需求 | 需求详情页的按钮写「确定」，用户看不出这是「关注」这个动作 | `demand.action.confirm` | 按钮动词 | P1 |
| 47 | `pages/events/index` | 报名后将订阅活动提醒，为了提供更好的服务 | 报名后会给你发 1 条开场提醒，可在「设置与授权」随时关闭。 | 授权说明只有「为了提供更好的服务」，没写发什么、发几次、怎么关；订阅内容与频率全缺 | `events.subscribe.tip` | 授权与订阅 | P1 |
| 48 | `pages/settings/index` | 为了提供更好的服务，我们需要获取您的手机号 | 手机号只用于接收对接结果与活动通知，不会用于营销，可随时关闭。 | 授权说明只有「为了提供更好的服务」这一句空话，没写用途范围、保存期限和关闭方式 | `settings.phone.desc` | 授权与订阅 | P1 |
| 49 | `subpkg/me/pages/subscribe/index` | 为了提供更好的服务，请开启订阅消息 | 开启后，有新的匹配或活动开始时给你发 1 条提醒，可随时关闭。 | 订阅说明没写发什么内容、多久发一次，用户无法判断开启后会收到多少条 | `subscribe.tip` | 授权与订阅 | P1 |
| 50 | `pages/events/index` | 亲，名额有限哦！！！ | 每场限 30 家企业，报满即止。 | 称呼「亲」+ 三个感叹号，语气过热；「名额有限」是催单话术，不如给具体数字 | `events.hot` | 语气 | P1 |
| 51 | `(全页共用)` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `common.error.generic` | 错误与空态 | P1 |
| 52 | `(全页共用)` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `common.state.empty` | 错误与空态 | P1 |
| 53 | `pages/apply/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `apply.empty` | 错误与空态 | P1 |
| 54 | `pages/apply/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `硬编码 src/pages/apply/index.ts:32` | 错误与空态 | P1 |
| 55 | `pages/directory/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `directory.empty` | 错误与空态 | P1 |
| 56 | `pages/directory/index` | 加载失败 | 没能加载出来，请下拉刷新重试 | 只说「加载失败」，不区分网络问题还是服务问题，也没给重试动作 | `硬编码 src/pages/directory/index.ts:31` | 错误与空态 | P1 |
| 57 | `pages/events/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `events.empty` | 错误与空态 | P1 |
| 58 | `pages/events/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮（本页出现 2 次） | `硬编码 src/pages/events/index.ts:23 / 硬编码 src/pages/events/index.ts:31` | 错误与空态 | P1 |
| 59 | `pages/index/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `index.todo.empty` | 错误与空态 | P1 |
| 60 | `pages/match/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `match.empty` | 错误与空态 | P1 |
| 61 | `pages/match/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `硬编码 src/pages/match/index.ts:34` | 错误与空态 | P1 |
| 62 | `pages/messages/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `messages.empty` | 错误与空态 | P1 |
| 63 | `pages/messages/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `硬编码 src/pages/messages/index.ts:22` | 错误与空态 | P1 |
| 64 | `pages/profile/index` | 加载失败 | 没能加载出来，请下拉刷新重试 | 只说「加载失败」，不区分网络问题还是服务问题，也没给重试动作 | `硬编码 src/pages/profile/index.ts:38` | 错误与空态 | P1 |
| 65 | `pages/settings/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `settings.error` | 错误与空态 | P1 |
| 66 | `subpkg/me/pages/company/index` | 保存失败 | 资料没能保存，请检查必填项后重试 | 只说「保存失败」，不提示可能是必填项缺失，也没给重试动作 | `company.error.save` | 错误与空态 | P1 |
| 67 | `subpkg/me/pages/company/index` | 标签库加载失败 | 标签没能加载出来，请点「重试」 | 「标签库」是后台组件名，会员不知道那是什么；同时缺少重试动作 | `硬编码 src/subpkg/me/pages/company/index.ts:26` | 错误与空态 | P1 |
| 68 | `subpkg/me/pages/subscribe/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `硬编码 src/subpkg/me/pages/subscribe/index.ts:38` | 错误与空态 | P1 |
| 69 | `subpkg/service/pages/consult/index` | 操作失败 | 没能保存，请再试一次；仍然不行的话点「联系客服」，我们会帮你处理 | 错误提示只有「操作失败」四个字：没说明失败原因、没给下一步、没有失联出口，用户只能反复点同一个按钮 | `consult.error` | 错误与空态 | P1 |
| 70 | `subpkg/service/pages/demand/index` | 暂无数据 | 这里还没有内容。去「资源匹配」看看有没有适合你的需求 | 空态只有「暂无数据」，既不解释为什么空，也不告诉用户下一步能做什么，等于把用户堵在死页面 | `demand.empty` | 错误与空态 | P1 |
| 71 | `subpkg/service/pages/demand/index` | 加载失败 | 没能加载出来，请下拉刷新重试 | 只说「加载失败」，不区分网络问题还是服务问题，也没给重试动作 | `硬编码 src/subpkg/service/pages/demand/index.ts:21` | 错误与空态 | P1 |
| 72 | `pages/apply/index` | 催一下 | 提醒顾问跟进 | 「催一下」是口语化的两个字，用户不确定催的是谁、会有什么后果 | `apply.item.action` | 按钮动词 | P2 |
| 73 | `pages/about/index` | 版本 1.0.0, 更新于 2026-11 | 版本 1.0.0，更新于 2026 年 11 月 | 中文句子里用半角逗号、且「2026-11」是后台字段格式，不符合会员端写法 | `about.version` | 标点与符号 | P2 |
| 74 | `pages/match/index` | 如匹配结果不符合预期, 请联系您的专属顾问 | 如果推荐不合适，可以在「消息」里告诉你的顾问 | 半角逗号混用；「专属顾问」是新概念，前面页面没出现过，会员不知道是谁 | `match.tip` | 标点与符号 | P2 |
| 75 | `subpkg/service/pages/consult/index` | 请尽量描述清楚, 我们会尽快为您匹配资源 | 越具体越容易匹配，例如面积、行业、预算和期望落地时间。 | 输入框占位符里用半角逗号；「描述清楚」是要求而非帮助，没给填写示例 | `consult.placeholder.desc` | 标点与符号 | P2 |
| 76 | `pages/directory/index` | 你可以在下方筛选中选择您关注的企业 | 你可以在下方筛选里选择关注的企业 | 同一句里「你」「您」混用 | `directory.tip.mixed` | 语气一致性 | P2 |
| 77 | `pages/profile/index` | 你还没有登录，请先登录您的账号 | 登录后可查看你的申请与资料 | 一句话里「你」「您」混用；且只说「没有登录」，没说登录能得到什么 | `profile.guest` | 语气一致性 | P2 |
| 78 | `subpkg/me/pages/agreement/index` | 欢迎使用合序会员空间。我们非常重视您的个人信息保护。 | 欢迎使用合序会员空间。我们按《隐私保护指引》处理你的个人信息。 | 全文其余段落用「你」，此处用「您」；且「非常重视」是空承诺，没有指向可查的指引 | `agreement.p1` | 语气一致性 | P2 |
| 79 | `subpkg/me/pages/agreement/index` | 为了向您提供服务，我们会收集您的设备信息、位置信息与通讯录权限。 | 为了向你提供服务，我们会收集设备信息与位置信息；通讯录权限只在你主动授权时读取。 | 「您」与全文「你」不一致；且把「通讯录权限」和常规信息并列，没有说明是单独授权 | `agreement.p2` | 语气一致性 | P2 |
| 80 | `subpkg/me/pages/agreement/index` | 你可以在设置中关闭部分权限，关闭后可能影响功能使用。 | 你可以在「设置与授权」里关闭部分权限，关闭后对应功能将不可用。 | 前半句用「你」后半句用「您」；「设置」没有指到具体入口页名，「可能影响」含糊 | `agreement.p3` | 语气一致性 | P2 |
| 81 | `subpkg/me/pages/agreement/index` | 我们可能将您的信息共享给合作伙伴，以提供更完整的服务。 | 我们不会把你的信息共享给第三方，除非取得你的单独同意。 | 「可能共享」+「您」双重问题：既与另外三段的人称不一致，又给出了不确定的授权预期 | `agreement.p4` | 语气一致性 | P2 |
| 82 | `(全页共用)` | 系统错误，请联系管理员 | 系统暂时不可用，请稍后重试；仍未恢复可以在「消息」里找在线客服 | 把内部角色「管理员」暴露给会员，会员既不知道管理员是谁也联系不上，等于没有出口 | `common.error.system` | 错误与空态 | P2 |
| 83 | `pages/apply-detail/index` | 系统错误，请联系管理员 | 系统暂时不可用，请稍后重试；仍未恢复可以在「消息」里找在线客服 | 把内部角色「管理员」暴露给会员，会员既不知道管理员是谁也联系不上，等于没有出口 | `applyDetail.error` | 错误与空态 | P2 |

## 替换预演（真实重扫）

做法：把 8 条建议写回词条 JSON 的副本（`review/rehearsal/src/`），在副本上重跑 `check_copy.py`，与原件对比如下。

替换的 8 条：

```
替换 index.notice                 公海名单已更新，请尽快认领！  ->  有 3 条新的匹配机会，去看看
替换 index.kpi.health             健康分  ->  资料完整度
替换 match.subtitle               系统根据商机漏斗为你推荐  ->  根据你的行业与需求为你推荐
替换 index.todo.title             待办池  ->  待办事项
替换 applyDetail.step.pool        已进入公海  ->  等待平台为你分配顾问
替换 events.hot                   亲，名额有限哦！！！  ->  每场活动限 30 家企业，报满即止。
替换 settings.phone.desc          为了提供更好的服务，我们需要获取您的手机号  ->  手机号仅用于接收活动与对接结果通知，可在设置中关闭。
替换 common.state.empty           暂无数据  ->  还没有内容，去「资源匹配」看看适合你的需求
```

重扫对比：

| 规则 | 预演前 | 预演后 | 变化 |
| --- | --- | --- | --- |
| jargon | 35 | 30 | -5 |
| btn_nonverb | 12 | 12 | +0 |
| btn_vague | 1 | 1 | +0 |
| pronoun | 8 | 8 | +0 |
| punct | 3 | 3 | +0 |
| overheat | 1 | 0 | -1 |
| cold | 3 | 2 | -1 |
| auth_vague | 3 | 2 | -1 |
| auth_nofreq | 2 | 2 | +0 |
| err_nonext | 16 | 16 | +0 |
| err_internal | 2 | 2 | +0 |
| empty | 8 | 7 | -1 |

命中标签合计：94 -> 85（-9）
带疑点标签的词条：85 -> 78


# AC1 · 走查覆盖率报告

> 生成方式：`python scripts/build_reports.py`（读 inventory/pages.csv、shots/ 实际文件名、src/app.json 现算）。

## 结论

页面枚举来自 `src/app.json`（含 2 个分包），共 **15** 页，全部完成游客态与登录态两种状态的走查与取证，
覆盖率 **100.0%**；`shots/` 实际落地 **30** 张 PNG，与「页面 × 2 状态」逐一对应，缺图 **0** 张。

## 页面清单与取证状态

| # | 页面路径 | 页面名 | 所属分包 | 游客可直接浏览 | 已走查 | 游客截图 | 登录截图 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `pages/index/index` | index | main | 否 | 是 | 有 | 有 |
| 2 | `pages/directory/index` | directory | main | 是 | 是 | 有 | 有 |
| 3 | `pages/match/index` | match | main | 是 | 是 | 有 | 有 |
| 4 | `pages/apply/index` | apply | main | 否 | 是 | 有 | 有 |
| 5 | `pages/apply-detail/index` | apply-detail | main | 否 | 是 | 有 | 有 |
| 6 | `pages/events/index` | events | main | 是 | 是 | 有 | 有 |
| 7 | `pages/messages/index` | messages | main | 否 | 是 | 有 | 有 |
| 8 | `pages/profile/index` | profile | main | 否 | 是 | 有 | 有 |
| 9 | `pages/settings/index` | settings | main | 否 | 是 | 有 | 有 |
| 10 | `pages/about/index` | about | main | 是 | 是 | 有 | 有 |
| 11 | `subpkg/service/pages/consult/index` | consult | service | 否 | 是 | 有 | 有 |
| 12 | `subpkg/service/pages/demand/index` | demand | service | 否 | 是 | 有 | 有 |
| 13 | `subpkg/me/pages/company/index` | company | me | 否 | 是 | 有 | 有 |
| 14 | `subpkg/me/pages/subscribe/index` | subscribe | me | 否 | 是 | 有 | 有 |
| 15 | `subpkg/me/pages/agreement/index` | agreement | me | 是 | 是 | 有 | 有 |

## 统计

| 指标 | 数值 |
| --- | --- |
| 页面总数（主包 + 分包） | 15 |
| 主包页面 | 10 |
| 分包数 | 2（me、service） |
| 分包页面 | 5 |
| 已走查页面 | 15 |
| 覆盖率 | 100.0% |
| 截图张数 | 30 |
| 缺图 | 0 张 |

**缺图清单**：无

## 取证环境

- 工具：微信开发者工具 `wechatide` skill 0.3.11，clientName 按 dsh / ide / compiler / runtime 逐个登记使用与归还。
- AppID：`wxe31bc806057b0c24`（非 touristappid）。
- 链路：`project_import` → `open_project_window` → `simulator_open_page --page ... --query ...` → `simulator_screenshot --optimize false`，每页开页面后等待 3 秒再截，避免白屏。
- 状态区分走入口参数：`?guest=1` 渲染游客视角，`?guest=0` 渲染会员视角；不做 DOM 注入（DOM 注入不落值）。
- 截图分辨率 429×926（模拟器默认 iPhone 逻辑分辨率）。

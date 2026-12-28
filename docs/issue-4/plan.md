# Plan: Issue #4 — 财务智能体前端模块

## 1. 需求理解确认

- Issue Spec（评论 8153060978）范围明确：仅前端界面、新增独立路由 `/finance`、总账与报销两个视图、数据在浏览器内存、不新增后端 API/数据库。
- 无需要追问的开放问题（Spec「Open Questions: 无」）。

## 2. 任务类型与复杂度

- 类型：feature（前端界面新增）。
- 复杂度：中等 —— 改动集中于 `app.py`（新增常量 + 路由）、`test_app.py`（新增用例）、`README.md`（端点说明）；无架构变更、无外部依赖。

## 3. 方案设计

### 3.1 路由与模板

- `app.py` 新增模块级常量 `FINANCE_PAGE_HTML`（完整独立页面，含内联 CSS/JS）。
- 新增 `@app.route("/finance")` → `render_template_string(FINANCE_PAGE_HTML)`。
- 不复用 `PAGE_HTML`、不修改 `index()` 与现有 API，保证零回归风险。

### 3.2 页面结构

```
/finance
├─ 顶部标题 + 说明（本期仅前端界面，刷新后数据清空）
├─ 视图入口：按钮「总账」「报销」（tab 切换，默认总账）
├─ #ledgerView（总账视图）
│   ├─ 录入表单：类型(收入/支出) / 金额 / 分类 / 说明 / 日期 + 添加按钮
│   ├─ 汇总区：收入合计 / 支出合计 / 结余
│   └─ 流水列表（表格：日期 / 类型 / 分类 / 说明 / 金额）
└─ #reimbView（报销视图）
    ├─ 提交表单：金额 / 说明 + 提交按钮
    └─ 报销列表（说明 / 金额 / 状态 / 提交时间）
```

### 3.3 前端逻辑（原生 JS，页面内存状态）

| 状态 | 说明 |
|------|------|
| `ledger = []` | 总账流水：`{id, type, amount, category, note, date}` |
| `reimbursements = []` | 报销单：`{id, amount, note, status, time}` |

| 函数 | 职责 |
|------|------|
| `switchView(name)` | 切换总账/报销视图（按钮高亮 + 视图显隐） |
| `addLedgerEntry()` | 校验金额 > 0 / 日期必填 → 写入 `ledger` → `renderLedger()` |
| `renderLedger()` | 渲染流水列表 + 计算收入合计 / 支出合计 / 结余 |
| `submitReimbursement()` | 校验金额 > 0 且说明非空 → 写入 `reimbursements`（status 默认「待审批」）→ `renderReimb()` |
| `renderReimb()` | 渲染报销列表与状态标签 |
| `esc(s)` | HTML 转义，防止用户输入注入 |

- 金额统一用 `Number(...)` 解析并 `toFixed(2)` 展示；汇总用累加 `reduce`。
- 校验失败在表单内提示（`#ledgerError` / `#reimbError`），不用 `alert`。
- 空列表展示占位文案。

### 3.4 关键设计决策

| 决策 | 选择 | 理由 |
|------|------|------|
| 数据存储 | 浏览器端 JS 内存 | 用户确认本期仅前端界面 |
| 页面形态 | 新增 `/finance` | 用户确认新增独立路由，不替换首页 |
| 视图组织 | 单路由 + 两个页签 | 与单文件风格一致，结构简单 |
| 模板渲染 | `render_template_string`（无 Jinja 变量） | 与 `PAGE_HTML` 保持一致；模板中避免 `{{`/`{%` 字面量 |

## 4. 变更文件清单

| 文件 | 变更 | 说明 |
|------|------|------|
| `docs/issue-4/spec.md`、`plan.md`、`task.md` | 新增 | 需求文档与任务拆解 |
| `test_app.py` | 修改 | 新增 `/finance` 页面与关键元素测试（TDD 先行 RED） |
| `app.py` | 修改 | 新增 `FINANCE_PAGE_HTML` 常量与 `/finance` 路由（GREEN） |
| `README.md` | 修改 | 端点表补充 `/finance` 与财务模块说明 |

## 5. 测试策略

- `test_app.py`（unittest + `app.test_client()`）
  - `test_finance_page_returns_200`
  - `test_finance_page_has_ledger_and_reimburse_views`
  - `test_finance_page_ledger_form_and_summary_elements`
  - `test_finance_page_reimburse_form_and_default_status`
  - 现有 5 个回归用例保持通过
- 前端交互（录入/汇总/报销提交）为纯客户端 JS，通过页面静态元素与函数定义断言 + 浏览器手工/QA 复核验证。

## 6. 风险与缓解

| 风险 | 影响 | 缓解 |
|------|------|------|
| Jinja 解析内联 JS 时 `{{` 冲突 | 页面 500 | 模板中不出现 `{{`/`{%` 字面量；测试断言 200 与内容 |
| 用户输入 XSS | 中 | `esc()` 转义后拼入 innerHTML |
| 改动误伤现有功能 | 中 | 仅新增常量与路由，不触碰现有代码路径；回归用例覆盖 |
| 前端内存数据刷新即丢 | 低 | 页面显式提示 |
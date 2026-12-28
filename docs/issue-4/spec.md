# Spec: Issue #4 — 财务智能体（前端模块）

> 来源：Issue #4 Spec 评论（评论 id 8153060978）｜范围已由仓库属主确认

## 1. Objective

- 在现有 Mood Tracker Flask 应用中新增「财务智能体」前端模块，提供财务数据录入与汇总界面。
- 用户价值：在同一应用内完成总账收支流水记录/查看与报销单提交/状态查看。
- 目标用户：需要轻量财务记录的个人 / 团队用户。
- 成功标准：`/finance` 可访问；总账视图展示收支流水与收入/支出/结余汇总；报销视图可提交报销单并查看列表状态；现有功能与测试全部保持通过。

## 2. Scope

### In Scope

- 新增独立路由 `/finance`（不替换现有首页 `/`），页面内含「总账」「报销」两个视图入口（页签切换）。
- 总账视图：录入收支流水（类型 收入/支出、金额、分类、说明、日期），展示流水列表，并实时展示收入合计、支出合计、结余汇总。
- 报销视图：提交报销单（金额 + 说明），展示报销列表及每单状态（新提交默认「待审批」）。
- 财务数据在浏览器端 JS 内存中维护（仅前端界面，刷新后清空），不新增后端业务 API 或数据库。
- 不破坏现有 `/`、`/api/moods`（GET/POST）、`/api/stats`、`/health`。

### Out of Scope

- 后端财务 API、数据库 / SQLite 持久化、登录鉴权。
- 预算、报表、报销审批流程（状态流转）。
- 自然语言 / 对话式记账与自动分类（「智能体」仅指财务数据录入与汇总界面）。

## 3. Commands

```
安装依赖: pip install -r requirements.txt
运行测试: python -m pytest test_app.py -v
启动应用: python app.py            # http://localhost:5000
```

## 4. Project Structure

```
app.py            → Flask 路由 + 内联 HTML 模板（PAGE_HTML / FINANCE_PAGE_HTML）
test_app.py       → unittest 用例（test_client 驱动）
README.md         → 端点说明
docs/issue-4/     → spec.md / plan.md / task.md
```

## 5. Code Style

沿用 `app.py` 现有风格：单文件路由函数 + 模块级内联模板常量；财务页面模板独立为 `FINANCE_PAGE_HTML` 常量，通过 `render_template_string` 渲染（与 `PAGE_HTML` 一致）。

```python
FINANCE_PAGE_HTML = """<!DOCTYPE html>
<html lang="zh">
...
</html>
"""


@app.route("/finance")
def finance():
    return render_template_string(FINANCE_PAGE_HTML)
```

前端：原生 JS（无框架、无外部依赖），数据用页面内数组维护，DOM 渲染用 `textContent` / 转义函数避免注入。

## 6. Testing Strategy

- 框架：`unittest`（仓库现有 `test_app.py` 写法），通过 `app.test_client()` 请求。
- 覆盖点：
  - `GET /finance` 返回 200，页面包含「总账」「报销」两个视图入口
  - 页面包含总账录入表单（类型/金额/分类/说明/日期）、流水列表容器、收入合计/支出合计/结余汇总元素
  - 页面包含报销提交表单（金额/说明）、报销列表容器，并包含默认状态文案「待审批」
  - 页面包含视图切换逻辑与汇总计算逻辑（客户端内存数据）
  - 现有回归用例（`/health`、`/`、`/api/moods`、`/api/stats`）保持通过
- 断言只针对确定性内容（不依赖时间/随机/网络）。

## 7. Boundaries

- Always do: 运行测试后再提交；只修改 Issue 范围内的文件；保持现有路由与 `records` 逻辑不变。
- Ask first: 新增外部依赖、改动现有 API 行为、引入数据库。
- Never do: 提交密钥；新增后端财务 API / 数据库；修改无关代码。

## 8. Acceptance Criteria

- [ ] `GET /finance` 返回 200，页面包含「总账」与「报销」两个视图入口
- [ ] 总账视图可录入收支流水，列表展示流水，并展示收入合计、支出合计、结余汇总（金额与汇总随录入更新）
- [ ] 报销视图可提交报销单（金额 + 说明），提交后出现在报销列表并显示状态（默认「待审批」）
- [ ] 现有 `/`、`/api/moods`（GET/POST）、`/api/stats`、`/health` 行为不变
- [ ] 所有现有测试通过，新增测试覆盖 `/finance` 页面与关键元素
- [ ] 不新增后端财务 API、数据库或外部依赖
# Task: Issue #4 — 财务智能体前端模块

## Task 1: 需求文档与方案

**Description:** 依据 Issue Spec 输出 `docs/issue-4/spec.md`、`plan.md`、`task.md`。
**Acceptance:** 三份文档落盘并在 Issue 评论告知。
**Status:** done

## Task 2: 测试先行（RED）

**Description:** 在 `test_app.py` 新增 `/finance` 用例：200、总账/报销视图入口、总账表单与汇总元素、报销表单与默认状态「待审批」。
**Acceptance:** 新用例运行失败（路由不存在），现有用例仍通过。
**Status:** done

## Task 3: 实现 `/finance` 页面与路由（GREEN）

**Description:** 在 `app.py` 新增 `FINANCE_PAGE_HTML` 与 `/finance` 路由；实现总账录入/列表/汇总与报销提交/列表/状态的前端逻辑（浏览器端内存）。
**Acceptance:** 新增与现有测试全部通过。
**Status:** done

## Task 4: 更新 README

**Description:** 端点表补充 `/finance`，新增「财务模块」说明（仅前端内存数据）。
**Acceptance:** README 包含 `/finance` 端点说明。
**Status:** done

## Task 5: 五轴自审查与 PR 交付

**Description:** 正确性/安全/性能/可维护性/测试 五轴自审查；建 PR、Issue 评论、A2A QA。
**Acceptance:** 自审查通过；PR 创建成功并通知 QA。
**Status:** done
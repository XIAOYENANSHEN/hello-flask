"""心情追踪器单元测试"""
import unittest
from app import app


class TestMoodTracker(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_health(self):
        r = self.client.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["status"], "ok")

    def test_index(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)

    def test_record_and_get_moods(self):
        r = self.client.post("/api/moods", json={"score": 5, "note": "great day"})
        self.assertEqual(r.status_code, 201)
        data = r.get_json()
        self.assertEqual(data["score"], 5)
        self.assertEqual(data["note"], "great day")

        r = self.client.get("/api/moods")
        self.assertEqual(r.status_code, 200)
        moods = r.get_json()
        self.assertTrue(len(moods) >= 1)

    def test_invalid_score(self):
        r = self.client.post("/api/moods", json={"score": 99})
        self.assertEqual(r.status_code, 400)

    def test_stats(self):
        self.client.post("/api/moods", json={"score": 3})
        r = self.client.get("/api/stats")
        self.assertEqual(r.status_code, 200)
        data = r.get_json()
        self.assertIn("total", data)
        self.assertIn("avg", data)
        self.assertIn("distribution", data)


class TestFinancePage(unittest.TestCase):
    """财务智能体前端页面（/finance）用例"""

    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_finance_page_returns_200(self):
        r = self.client.get("/finance")
        self.assertEqual(r.status_code, 200)
        self.assertIn("text/html", r.headers.get("Content-Type", ""))

    def test_finance_page_has_two_views(self):
        html = self.client.get("/finance").get_data(as_text=True)
        # 两个视图入口（页签）与其容器
        self.assertIn('id="tabLedger"', html)
        self.assertIn('id="tabReimburse"', html)
        self.assertIn('id="ledgerView"', html)
        self.assertIn('id="reimburseView"', html)
        self.assertIn("总账", html)
        self.assertIn("报销", html)

    def test_finance_ledger_form_and_summary(self):
        html = self.client.get("/finance").get_data(as_text=True)
        # 总账录入表单关键元素
        for element_id in (
            "ledgerType",
            "ledgerAmount",
            "ledgerCategory",
            "ledgerNote",
            "ledgerDate",
            "ledgerAddBtn",
            "ledgerList",
        ):
            self.assertIn('id="%s"' % element_id, html)
        # 汇总元素：收入合计 / 支出合计 / 结余
        for element_id in ("totalIncome", "totalExpense", "balance"):
            self.assertIn('id="%s"' % element_id, html)
        self.assertIn("收入合计", html)
        self.assertIn("支出合计", html)
        self.assertIn("结余", html)
        # 收支类型选项
        self.assertIn('value="income"', html)
        self.assertIn('value="expense"', html)

    def test_finance_reimburse_form_and_default_status(self):
        html = self.client.get("/finance").get_data(as_text=True)
        for element_id in (
            "reimbAmount",
            "reimbNote",
            "reimbSubmitBtn",
            "reimbList",
        ):
            self.assertIn('id="%s"' % element_id, html)
        # 新提交报销单默认状态
        self.assertIn("待审批", html)

    def test_finance_page_has_client_side_logic(self):
        html = self.client.get("/finance").get_data(as_text=True)
        # 浏览器端内存数据与交互函数（无后端财务 API）
        for fn in ("addLedgerEntry", "renderLedger", "submitReimbursement", "switchView"):
            self.assertIn("function %s(" % fn, html)
        self.assertNotIn("/api/finance", html)

    def test_existing_routes_unchanged_by_finance(self):
        self.client.get("/finance")
        self.assertEqual(self.client.get("/health").get_json()["status"], "ok")
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/api/moods").status_code, 200)
        self.assertEqual(self.client.get("/api/stats").status_code, 200)


if __name__ == "__main__":
    unittest.main()

"""Common test suite T1-T10 (same cases are replicated in the low-code build).
Run: python -m unittest -v
"""
import unittest
from tracker import check_task

TODAY = "2026-11-30"


class CommonSuite(unittest.TestCase):
    def check(self, title, due, prio):
        return check_task(title, due, prio, TODAY)

    def test_T1_normal_ok(self):
        r = self.check("Write report", "2026-12-10", "medium")
        self.assertEqual((r["ok"], r["status"], r["days_left"]), (True, "OK", 10))

    def test_T2_overdue(self):
        r = self.check("Pay lab fee", "2026-11-29", "low")
        self.assertEqual((r["status"], r["days_left"]), ("OVERDUE", -1))

    def test_T3_due_today_boundary(self):
        r = self.check("Submit A6", "2026-11-30", "low")
        self.assertEqual((r["status"], r["days_left"]), ("DUE_SOON", 0))

    def test_T4_high_3_days_boundary_soon(self):
        r = self.check("Prepare demo", "2026-12-03", "high")
        self.assertEqual((r["status"], r["days_left"]), ("DUE_SOON", 3))

    def test_T5_high_4_days_boundary_ok(self):
        r = self.check("Prepare demo", "2026-12-04", "high")
        self.assertEqual((r["status"], r["days_left"]), ("OK", 4))

    def test_T6_bad_date_format(self):
        r = self.check("Task", "30-11-2026", "high")
        self.assertFalse(r["ok"])
        self.assertIn("due_date: must be in YYYY-MM-DD format", r["errors"])

    def test_T7_impossible_date(self):
        r = self.check("Task", "2026-02-30", "high")
        self.assertFalse(r["ok"])
        self.assertIn("due_date: is not a real calendar date", r["errors"])

    def test_T8_blank_title(self):
        r = self.check("   ", "2026-12-10", "low")
        self.assertFalse(r["ok"])
        self.assertIn("title: must not be empty", r["errors"])

    def test_T9_invalid_priority(self):
        r = self.check("Task", "2026-12-10", "urgent")
        self.assertFalse(r["ok"])
        self.assertIn("priority: must be one of low, medium, high", r["errors"])

    def test_T10_repeated_operation(self):
        a = self.check("Task", "2026-12-01", "medium")
        b = self.check("Task", "2026-12-01", "medium")
        self.assertEqual(a, b)
        self.assertEqual(a["status"], "DUE_SOON")


if __name__ == "__main__":
    unittest.main()

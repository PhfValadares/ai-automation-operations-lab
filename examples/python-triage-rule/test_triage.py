import unittest

from triage import classify, triage


class TestClassify(unittest.TestCase):
    def test_interview_alerts_immediately(self):
        self.assertEqual(classify("interview"), "immediate_alert")

    def test_automated_alert_is_grouped(self):
        self.assertEqual(classify("automated_alert"), "group_in_digest")

    def test_deadline_is_highlighted(self):
        self.assertEqual(classify("deadline"), "highlight_in_digest")

    def test_newsletter_is_brief(self):
        self.assertEqual(classify("newsletter"), "brief_or_omit")

    def test_unknown_category_uses_safe_default(self):
        self.assertEqual(classify("something_new"), "brief_or_omit")

    def test_triage_attaches_actions(self):
        messages = [{"category": "interview"}, {"category": "deadline"}]
        result = triage(messages)
        self.assertEqual([m["action"] for m in result],
                         ["immediate_alert", "highlight_in_digest"])


if __name__ == "__main__":
    unittest.main()

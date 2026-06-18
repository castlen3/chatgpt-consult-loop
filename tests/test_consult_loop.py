import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import consult_loop


class ConsultLoopTests(unittest.TestCase):
    def test_find_placeholders_returns_unique_sorted_names(self):
        content = "{{b}} {{ a }} {{b}}"
        self.assertEqual(consult_loop.find_placeholders(content), ["a", "b"])


    def test_load_template_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            consult_loop.load_template("does_not_exist")

    def test_fill_template_strict_detects_missing_values(self):
        with self.assertRaises(ValueError) as ctx:
            consult_loop.fill_template(
                "plan_review",
                strict=True,
                **{
                    "原始任務描述": "task",
                    "Worker 的理解": "understanding",
                    "步驟列表": "steps",
                    "限制條件": "limits",
                },
            )
        self.assertIn("風險項目", str(ctx.exception))

    def test_fill_template_replaces_all_stuck_attempt_fields(self):
        prompt = consult_loop.fill_template(
            "stuck_after_two_failures",
            strict=True,
            **{
                "原始任務描述": "task",
                "目前嘗試達成的目標": "subgoal",
                "是否涉及任務類型切換": "否，同一類型問題",
                "第一次做法": "first action",
                "第一次結果": "first result",
                "第一次錯誤": "first error",
                "第二次做法": "second action",
                "第二次結果": "second result",
                "第二次錯誤": "second error",
                "變更清單": "changes",
                "Worker 認為的原因": "hypothesis",
                "Worker 想問的問題": "question",
            },
        )
        self.assertNotIn("{{", prompt)
        self.assertIn("first action", prompt)
        self.assertIn("second action", prompt)
        self.assertIn("否，同一類型問題", prompt)


    def test_fill_template_replaces_all_strategy_shift_fields(self):
        prompt = consult_loop.fill_template(
            "strategy_shift_review",
            strict=True,
            **{
                "原始任務描述": "benchmark model throughput",
                "目前已完成的部分": "ran 3 benchmarks successfully",
                "原本問題類型": "performance tuning",
                "現在問題類型": "Windows process lifecycle / deployment",
                "觸發停損的原因": "benchmark process hangs after OS update",
                "已嘗試的診斷": "checked logs, retried with clean env",
                "目前觀察到的現象": "process exits silently with code 1",
                "Worker 的根因假設": "OS-level permission or service change",
                "可選策略": "A) rollback OS update B) check service config C) ask supervisor",
                "Worker 建議的下一步": "ask supervisor — too many unknowns",
                "需要 supervisor 決策的問題": "should we rollback or investigate further",
            },
        )
        self.assertNotIn("{{", prompt)
        self.assertIn("benchmark model throughput", prompt)
        self.assertIn("Windows process lifecycle / deployment", prompt)
        self.assertIn("A) rollback OS update", prompt)
        self.assertIn("ask supervisor", prompt)


    def test_get_next_log_number_ignores_non_numeric_prefixes(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            log_dir = Path(tmpdir)
            (log_dir / "notes.md").write_text("ignore", encoding="utf-8")
            (log_dir / "003_plan_review.md").write_text("existing", encoding="utf-8")
            with patch.object(consult_loop, "LOG_DIR", log_dir):
                self.assertEqual(consult_loop.get_next_log_number(), 4)

    def test_save_round_creates_sequential_log(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch.object(consult_loop, "LOG_DIR", Path(tmpdir)):
                first = consult_loop.save_round("plan_review", "prompt", "answer")
                second = consult_loop.save_round("completion_review", "prompt", "answer")

        self.assertEqual(first.name, "001_plan_review.md")
        self.assertEqual(second.name, "002_completion_review.md")


    def test_save_round_includes_worker_judgment_when_present(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            with patch.object(consult_loop, "LOG_DIR", Path(tmpdir)):
                path = consult_loop.save_round(
                    "plan_review",
                    "prompt",
                    "answer",
                    worker_judgment="adopted",
                )
                content = path.read_text(encoding="utf-8")

        self.assertIn("## Worker Judgment", content)
        self.assertIn("adopted", content)


if __name__ == "__main__":
    unittest.main()

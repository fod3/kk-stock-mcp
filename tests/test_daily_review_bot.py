import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))

import daily_review_bot


class DailyReviewBotRenderTest(unittest.TestCase):
    def test_fmt_strips_integral_float_and_keeps_missing_visible(self):
        self.assertEqual(daily_review_bot.fmt(13.0), "13")
        self.assertEqual(daily_review_bot.fmt(None), "—")
        self.assertEqual(daily_review_bot.fmt(19.6, "%"), "19.6%")

    def test_render_report_keeps_boundaries_and_disclaimer(self):
        report = daily_review_bot.render_report(
            "2026-12-18",
            {"limit_up": 50, "limit_down": 12, "broken_limit": 17, "seal_rate_pct": 74.6, "zhaban_rate_pct": 25.4, "max_board": 3, "lianban": 10},
            {"tiers": [{"board": 3, "count": 1, "stocks": [{"code": "002045", "name": "示例股", "reason": "示例原因", "ident": 13.0}]}]},
            {
                "lookback_days": 60,
                "window": {"sample": 10, "promoted": 2, "rate_pct": 20.0},
                "all_time_baseline": {"sample": 100, "rate_pct": 16.5},
                "latest_day": {"date_iso": "2026-12-18", "rate_pct": 20.0},
                "delta_pp_vs_baseline": 3.1,
                "latest_rate_percentile_120d": 76,
                "method_note": "晋级率只陈述历史相关性",
            },
            {"clusters": [{"theme": "示例题材", "member_count": 2, "max_streak": 1, "members": [{"code": "000001", "name": "甲"}]}], "returned_cluster_count": 1, "total_cluster_count": 2},
            {"themes": [{"name": "示例题材", "stage": "试爆", "count_today": 2, "peak": 4, "leader": {"name": "示例股", "board": 2}}], "truncated": True, "data_asof": "2026-12-18", "window_start": "2026-12-07", "window_end": "2026-12-18"},
            "复盘归档自2021-10起连续覆盖1262个交易日",
        )
        for needle in (
            "# A股涨停复盘日报（2026-12-18）",
            "| 涨停家数 | 50 |",
            "`002045` 示例股（示例原因；辨识度13）",
            "近60个归档交易日窗口 | 10 | 2 / 20%",
            "示例股（2板）",
            "截断披露：题材分组返回1/2个。",
            "数据仅供研究参考，不构成投资建议",
        ):
            self.assertIn(needle, report)
        self.assertNotIn("明天涨", report)
        self.assertNotIn("交易指令", report)


if __name__ == "__main__":
    unittest.main()

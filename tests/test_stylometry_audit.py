from __future__ import annotations
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import stylometry_audit as sa  # noqa: E402


class StylometryAuditTests(unittest.TestCase):
    def test_lexicon_has_168_multilingual_entries(self):
        lex = sa.load_lexicon()
        self.assertEqual(len(lex), 168)
        langs = {r["lang"] for r in lex}
        self.assertEqual(langs, {"en", "zh", "ja", "ko"})

    def test_synthetic_english_passage_flagged_high(self):
        sample = (
            "In today's fast-paced world, it is worth noting that artificial intelligence "
            "has become a game-changer—delving into a rich tapestry of seamless workflows. "
            "Furthermore, organizations must leverage robust frameworks to navigate the complexities "
            "of this ever-evolving landscape. In conclusion, I hope this helps!"
        )
        res = sa.audit_text(sample)
        self.assertEqual(res["language"], "en")
        self.assertGreaterEqual(res["high_weight_hits"], 5)
        self.assertGreaterEqual(res["dash_count"], 1)
        self.assertGreaterEqual(res["stylometric_risk_score"], 60)

    def test_clean_human_bursty_english_passes_low_risk(self):
        sample = (
            "Stop caching live state. "
            "Every time your memory plugin copies a file path into a vector store, it creates a second copy that starts rotting on the next commit. "
            "Why pay for embeddings just to poison your own context window? "
            "Read code from HEAD, keep decisions in plain Markdown, and verify every server key with a real shell probe."
        )
        res = sa.audit_text(sample)
        self.assertEqual(res["high_weight_hits"], 0)
        self.assertEqual(res["dash_count"], 0)
        self.assertGreater(res["burstiness_cv"], 0.42)
        self.assertLess(res["stylometric_risk_score"], 28)

    def test_chinese_detection_and_pseudo_colloquial_tells(self):
        sample = "讲真，值得注意的是，在这个背景下我们必须构建底层逻辑闭环。综上所述，希望对你有帮助。"
        res = sa.audit_text(sample)
        self.assertEqual(res["language"], "zh")
        self.assertGreaterEqual(res["high_weight_hits"], 4)

    def test_japanese_and_korean_detection(self):
        ja = "言うまでもなく、特筆すべきはこの技術のシームレスな統合です。お役に立てれば幸いです。"
        ko = "주목할 만한 것은 이 시스템의 패러다임 전환입니다. 도움이 되셨길 바랍니다."
        self.assertEqual(sa.audit_text(ja)["language"], "ja")
        self.assertGreaterEqual(sa.audit_text(ja)["high_weight_hits"], 2)
        self.assertEqual(sa.audit_text(ko)["language"], "ko")
        self.assertGreaterEqual(sa.audit_text(ko)["high_weight_hits"], 2)

    def test_ilang_prescription_is_pure_ascii(self):
        res = sa.audit_text("讲真，值得注意的是这是一段测试文本。")
        blk = res["ilang_prescription"]
        self.assertTrue(blk.startswith("::ILANG::v5.0"))


if __name__ == "__main__":
    unittest.main()

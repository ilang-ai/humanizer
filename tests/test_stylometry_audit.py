import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import ilang_judge_validator as jv
from stylometry_audit import audit_text, load_lexicon


class TestForensicAttributionAndProvisionalJudge(unittest.TestCase):
    def test_lexicon_integrity_168_items(self):
        records = load_lexicon()
        self.assertEqual(len(records), 168)
        langs = {r["lang"] for r in records}
        self.assertEqual(langs, {"en", "zh", "ja", "ko"})
        for r in records:
            self.assertIn("forensic_signal_class", r)
            self.assertIn("human_baseline_contrast", r)

    def test_convergent_english_synthetic_prose(self):
        slop = (
            "In today's fast-paced world, it is worth noting that artificial intelligence has become a game-changer—"
            "delving into a rich tapestry of seamless workflows. Furthermore, teams must leverage robust pipelines to "
            "navigate the complexities of this ever-evolving landscape. In conclusion, I hope this helps!"
        )
        res = audit_text(slop)
        self.assertEqual(res["verdict_band"], "convergent_synthetic_signature")
        self.assertGreaterEqual(res["synthetic_signal_index"], 65)
        self.assertEqual(res["provisional_judge"]["mode"], "M3")
        vec, mode, _, _ = jv.parse_judge_block(res["provisional_judge"]["judge_block"].splitlines())
        self.assertEqual(mode, jv.f_v5(vec))

    def test_esl_grey_zone_routes_to_m5_indeterminate(self):
        esl = (
            " Distributed storage systems process large volumes of telemetry data across regional clusters. "
            "Furthermore, replication protocols maintain state consistency during network partitions. "
            "Moreover, consensus algorithms bound recovery latency under node failures. "
            "Therefore, operators monitor quorum health continuously in production."
        )
        res = audit_text(esl)
        self.assertEqual(res["verdict_band"], "indeterminate_grey_zone")
        self.assertEqual(res["provisional_judge"]["mode"], "M5")
        vec, mode, _, _ = jv.parse_judge_block(res["provisional_judge"]["judge_block"].splitlines())
        self.assertEqual(mode, jv.f_v5(vec))

    def test_short_snippet_routes_to_m5_indeterminate(self):
        short = "Short snippet without enough sentences to estimate burstiness."
        res = audit_text(short)
        self.assertEqual(res["verdict_band"], "indeterminate_short_sample")
        self.assertEqual(res["provisional_judge"]["mode"], "M5")

    def test_authentic_human_prose_baseline(self):
        human = (
            "Stop trusting opaque single-number AI scores. A black-box percentage hides every feature weight and "
            "punishes non-native scholars who write clean, declarative sentences under tight word limits. "
            "Why call a secret neural guess 'evidence'? Count exact lexical multipliers, publish every open counterexample, "
            "and state 'indeterminate' whenever statistical support falls short."
        )
        res = audit_text(human)
        self.assertEqual(res["verdict_band"], "consistent_with_human_baseline")
        self.assertEqual(res["high_weight_hits"], 0)
        self.assertEqual(res["dash_count"], 0)
        vec, mode, _, _ = jv.parse_judge_block(res["provisional_judge"]["judge_block"].splitlines())
        self.assertEqual(mode, jv.f_v5(vec))

    def test_chinese_synthetic_audit_keeps_pure_ascii_ilang(self):
        zh = "讲真，值得注意的是，在这个背景下我们必须打通底层逻辑——赋能团队实现认知跃迁。综上所述，希望对你有帮助。"
        res = audit_text(zh)
        self.assertEqual(res["language"], "zh")
        self.assertEqual(res["verdict_band"], "convergent_synthetic_signature")
        self.assertTrue(res["ilang_audit_record"].isascii())
        self.assertTrue(res["provisional_judge"]["judge_block"].isascii())


if __name__ == "__main__":
    unittest.main()

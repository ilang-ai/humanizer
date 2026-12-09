import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import ilang_judge_validator as jv
from stylometry_audit import audit_text, load_lexicon, lexicon_version, read_chain, verify_chain

FIX = ROOT / "tests" / "fixtures"
CHAIN = (FIX / "paper-chain-example.chain.txt").read_text(encoding="utf-8")
MANIFEST = (FIX / "paper-chain-example.manifest.txt").read_bytes()
VERDICT_WORDS = ("verdict_band", "synthetic_signal_index", "stylometric_risk_score")


class TestCountsAndTheModeOfTheAct(unittest.TestCase):
    def test_lexicon_integrity_168_items(self):
        records = load_lexicon()
        self.assertEqual(len(records), 168)
        self.assertEqual({r["lang"] for r in records}, {"en", "zh", "ja", "ko"})
        for r in records:
            self.assertIn("forensic_signal_class", r)
            self.assertIn("human_baseline_contrast", r)
        v = lexicon_version()
        self.assertEqual((v["version"], v["records"], v["doi"]), ("1.0.0", 168, "10.5281/zenodo.24882865"))

    def assert_no_verdict(self, res):
        for k in VERDICT_WORDS:
            self.assertNotIn(k, res)
        flat = str(res).lower()
        # the boundary sentences name what is never output; nothing else may say it
        for s in ("never:output_a_probability_or_a_verdict_that_a_person_or_a_passage_is_ai-written", "support no verdict on a person", "no verdict on a person", "no verdict on anyone"):
            flat = flat.replace(s, "")
        for phrase in ("verdict", "ai-written", "% ai", "probab", "signal_index"):
            self.assertNotIn(phrase, flat)
        self.assertEqual(res["lexicon"]["version"], "1.0.0")
        self.assertEqual(res["canon"]["release"], "5.1.8")
        vec, mode, _, _ = jv.parse_judge_block(res["provisional_judge"]["judge_block"].splitlines())
        self.assertEqual(mode, jv.f_v5(vec))
        self.assertTrue(res["provisional_judge"]["judge_block"].splitlines()[3].startswith("R:verifier_"))

    def test_convergent_english_synthetic_prose_is_counted_not_judged(self):
        slop = (
            "In today's fast-paced world, it is worth noting that artificial intelligence has become a game-changer—"
            "delving into a rich tapestry of seamless workflows. Furthermore, teams must leverage robust pipelines to "
            "navigate the complexities of this ever-evolving landscape. In conclusion, I hope this helps!"
        )
        res = audit_text(slop)
        self.assert_no_verdict(res)
        self.assertGreaterEqual(res["high_weight_hits"], 3)
        self.assertIn(res["provisional_judge"]["mode"], ("M1", "M2", "M3"))

    def test_esl_grey_zone_routes_to_m5_and_asks_for_the_record(self):
        esl = (
            " Distributed storage systems process large volumes of telemetry data across regional clusters. "
            "Furthermore, replication protocols maintain state consistency during network partitions. "
            "Moreover, consensus algorithms bound recovery latency under node failures. "
            "Therefore, operators monitor quorum health continuously in production."
        )
        res = audit_text(esl)
        self.assert_no_verdict(res)
        self.assertEqual(res["provisional_judge"]["mode"], "M5")
        self.assertIn("asks_the_author_for_the_record", res["provisional_judge"]["judge_block"])

    def test_short_snippet_routes_to_m5(self):
        res = audit_text("Short snippet without enough sentences to estimate burstiness.")
        self.assert_no_verdict(res)
        self.assertEqual(res["provisional_judge"]["mode"], "M5")

    def test_authentic_human_prose_counts_zero(self):
        human = (
            "Stop trusting opaque single-number AI scores. A black-box percentage hides every feature weight and "
            "punishes non-native scholars who write clean, declarative sentences under tight word limits. "
            "Why call a secret neural guess 'evidence'? Count exact lexical multipliers, publish every open counterexample, "
            "and state 'indeterminate' whenever statistical support falls short."
        )
        res = audit_text(human)
        self.assert_no_verdict(res)
        self.assertEqual(res["high_weight_hits"], 0)
        self.assertEqual(res["dash_count"], 0)

    def test_chinese_audit_keeps_pure_ascii_ilang(self):
        zh = "讲真，值得注意的是，在这个背景下我们必须打通底层逻辑——赋能团队实现认知跃迁。综上所述，希望对你有帮助。"
        res = audit_text(zh)
        self.assertEqual(res["language"], "zh")
        self.assert_no_verdict(res)
        self.assertTrue(res["ilang_audit_record"].isascii())
        self.assertTrue(res["provisional_judge"]["judge_block"].isascii())
        self.assertIn("lexicon:1.0.0", res["ilang_audit_record"])


class TestThePaperChain(unittest.TestCase):
    def test_no_chain_is_no_evidence(self):
        r = verify_chain("")
        self.assertFalse(r["present"])
        self.assertIn("ask the author", r["note"])

    def test_example_chain_present_intact_record_matches(self):
        r = verify_chain(CHAIN, MANIFEST)
        self.assertTrue(r["present"] and r["intact"], r["problems"])
        self.assertTrue(r["declaration_verbatim"].startswith('::FACT{key:authorship|by:@AUTHOR|words:"I wrote every section myself.'))
        self.assertEqual(r["declaration"]["by"], "@AUTHOR")
        self.assertEqual(r["judge"]["mode"], "M2")
        self.assertTrue(r["judge"]["mode_consistent"])
        self.assertTrue(r["record"]["shown"] and r["record"]["matches"])

    def test_record_not_shown_asks_the_author(self):
        r = verify_chain(CHAIN)
        self.assertTrue(r["intact"])
        self.assertFalse(r["record"]["shown"])
        self.assertIn("ask the author", r["record"]["note"])

    def test_one_byte_changed_is_broken(self):
        r = verify_chain(CHAIN.replace("M:M2", "M:M1"), MANIFEST)
        self.assertFalse(r["intact"])
        self.assertIn("f_v5 computes M2", r["problems"][0])
        r = verify_chain(CHAIN.replace('words:"I wrote', "words:I wrote"), MANIFEST)
        self.assertFalse(r["intact"])
        self.assertTrue(r["problems"][0].startswith("declaration"))

    def test_record_does_not_match(self):
        r = verify_chain(CHAIN, MANIFEST + b"x")
        self.assertFalse(r["intact"])
        self.assertTrue(any(p.startswith("record does not match") for p in r["problems"]))
        self.assertIn("sha256", r["record"])

    def test_read_chain_from_tex_and_text(self):
        tex = FIX / "example-with-chain.tex"
        tex.write_text("\\documentclass{article}\n\\begin{document}\nHello.\n\\end{document}\n\n" + "\n".join("% " + l for l in CHAIN.rstrip("\n").split("\n")) + "\n", encoding="utf-8")
        try:
            t = read_chain(tex)
        finally:
            tex.unlink()
        self.assertTrue(verify_chain(t, MANIFEST)["intact"])
        self.assertEqual(read_chain(FIX / "paper-chain-example.chain.txt").strip(), CHAIN.strip())

    def test_read_chain_from_docx_part(self):
        import io as _io
        import zipfile
        from xml.sax.saxutils import escape
        buf = _io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("[Content_Types].xml", "<Types/>")
            z.writestr("customXml/item1.xml", '<?xml version="1.0"?><chain xmlns="https://ilang.ai/ns/chain/" label="ai.ilang.chain">' + escape(CHAIN, {'"': "&quot;"}) + "</chain>")
        p = FIX / "example-with-chain.docx"
        p.write_bytes(buf.getvalue())
        try:
            t = read_chain(p)
        finally:
            p.unlink()
        self.assertTrue(verify_chain(t, MANIFEST)["intact"], verify_chain(t, MANIFEST)["problems"])

    def test_read_chain_from_pdf_xmp_bytes(self):
        from xml.sax.saxutils import escape
        p = FIX / "example-with-chain.pdf"
        p.write_bytes(b"%PDF-1.7\n1 0 obj\n<< /Type /Metadata /Subtype /XML >>\nstream\n<x:xmpmeta xmlns:x='adobe:ns:meta/'><rdf:RDF><rdf:Description xmlns:ai.ilang='https://ilang.ai/ns/chain/'><ai.ilang:chain>" + escape(CHAIN).encode("utf-8") + b"</ai.ilang:chain></rdf:Description></rdf:RDF></x:xmpmeta>\nendstream\nendobj\n%%EOF\n")
        try:
            t = read_chain(p)
        finally:
            p.unlink()
        self.assertTrue(verify_chain(t, MANIFEST)["intact"], verify_chain(t, MANIFEST)["problems"])


if __name__ == "__main__":
    unittest.main()

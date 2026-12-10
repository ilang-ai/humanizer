import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import ilang_judge_validator as jv
from stylometry_audit import audit_text, load_lexicon, lexicon_version, read_chain, subtraction, verify_chain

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
        self.assertEqual(res["canon"]["release"], "5.2.1")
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
        self.assertEqual(res["provisional_judge"]["mode"], "M5")
        self.assertIn("no_chain_asks_the_author_for_the_record", res["provisional_judge"]["judge_block"])
        with_chain = audit_text(slop, chain=verify_chain(CHAIN, MANIFEST))
        self.assertIn(with_chain["provisional_judge"]["mode"], ("M1", "M2"))
        self.assertIn("chain_intact_record_matches", with_chain["provisional_judge"]["judge_block"])
        broken = audit_text(slop, chain=verify_chain(CHAIN.replace("M:M2", "M:M1"), MANIFEST))
        self.assertEqual(broken["provisional_judge"]["mode"], "M5")
        self.assertIn("chain_broken", broken["provisional_judge"]["judge_block"])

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


    def test_read_chain_from_real_sealed_files(self):
        """Four files sealed by real writers, copied from ilang-spec products/paper-chain/records/run-2026-12-09:
        pikepdf 10.18 (the element carries its own xmlns attribute), pyHanko 0.38 signing the same file (the current
        packet is the second one and holds the chain as an attribute with &#10; and &quot;), LibreOffice 26.8 saving
        the docx (&quot; and &apos; in the part), Word 16.0 saving the docx (CRLF inside the part). Each reads back as
        the chain of the fixture, byte for byte once the label line is dropped, and verifies intact against the manifest."""
        want = "\n".join(l for l in CHAIN.strip().split("\n") if l.strip() != "ai.ilang.chain")
        for name in ("paper-chain-example.sealed.pdf", "paper-chain-example.sealed-signed.pdf",
                     "paper-chain-example.after-libreoffice.docx", "paper-chain-example.after-word.docx"):
            t = read_chain(FIX / name)
            self.assertEqual(t.strip(), want, name)
            r = verify_chain(t, MANIFEST)
            self.assertTrue(r["intact"], (name, r["problems"]))

    def test_read_chain_pdf_takes_the_current_packet_and_inflates(self):
        import zlib
        from xml.sax.saxutils import escape
        packet = lambda chain, tk: (b"<?xpacket begin='\xef\xbb\xbf' id='W5M0MpCehiHzreSzNTczkc9d'?><x:xmpmeta xmlns:x='adobe:ns:meta/' x:xmptk='" + tk + b"'><rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'><rdf:Description rdf:about='' xmlns:ai.ilang='https://ilang.ai/ns/chain/'><ai.ilang:chain>" + escape(chain).encode("utf-8") + b"</ai.ilang:chain></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end='w'?>")
        old = packet(CHAIN.replace("conf:confirmed", "conf:tentative"), b"first")
        cur = zlib.compress(packet(CHAIN, b"second"))
        p = FIX / "example-two-packets.pdf"
        p.write_bytes(b"%PDF-1.7\n2 0 obj\n<< /Type /Metadata /Subtype /XML /Length " + str(len(old)).encode() + b" >>\nstream\n" + old + b"\nendstream\nendobj\n%%EOF\n"
                      b"2 0 obj\n<< /Type /Metadata /Subtype /XML /Filter /FlateDecode /Length " + str(len(cur)).encode() + b" >>\nstream\n" + cur + b"\nendstream\nendobj\n%%EOF\n")
        try:
            t = read_chain(p)
        finally:
            p.unlink()
        self.assertIn("conf:confirmed", t)
        self.assertNotIn("conf:tentative", t)
        self.assertTrue(verify_chain(t, MANIFEST)["intact"], verify_chain(t, MANIFEST)["problems"])


class TestTheSubtraction(unittest.TestCase):
    ESL = (
        "Distributed storage systems process large volumes of telemetry data across regional clusters. "
        "Furthermore, replication protocols maintain state consistency during network partitions. "
        "Moreover, consensus algorithms bound recovery latency under node failures."
    )

    def test_verifier_items_carry_marks_and_difference_is_zero(self):
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(""))
        self.assertEqual(sb["verifier"]["difference"], 0)
        marks = {i["mark"] for i in sb["verifier"]["items"]}
        self.assertEqual(marks, {"verified", "inferred", "unknown"})
        for i in sb["verifier"]["items"]:
            self.assertTrue(i["by"])
        ai = [i for i in sb["verifier"]["items"] if i["stated"] == "whether the author wrote with AI"][0]
        self.assertEqual(ai["mark"], "unknown")
        self.assertIn("::STATE{@SUBTRACTION, verifier:0_on_7_items, declaration:no_chain,", rep["ilang_audit_record"])
        self.assertEqual(rep["provisional_judge"]["mode"], "M5")
        self.assertTrue(rep["ilang_audit_record"].isascii())

    def test_declaration_zero_when_record_matches_and_mode_consistent(self):
        ch = verify_chain(CHAIN, MANIFEST)
        rep = audit_text(self.ESL, chain=ch)
        sb = subtraction(rep, ch)
        self.assertEqual(sb["declaration"]["nonzero"], [])
        marks = {i["stated"]: i["mark"] for i in sb["verifier"]["items"]}
        self.assertEqual(marks["declaration matches the @DECLARATION form of PAPER-CHAIN 1.1: yes"], "verified")
        self.assertEqual(marks["declaration passes ilang_grammar_validator.py --lint --strict"], "unknown")
        self.assertEqual(marks["judge block matches the JUDGE v5.0 schema: yes"], "verified")
        self.assertEqual(marks["mode consistency: M=M2, f_v5(V)=M2"], "verified")
        self.assertEqual(marks["judge block passes ilang_judge_validator.py --check"], "unknown")
        items = {i["stated"].split("=")[0]: i for i in sb["declaration"]["items"]}
        self.assertEqual(items["record"]["difference"], 0)
        self.assertEqual(items["M"]["difference"], 0)
        self.assertTrue(items["ai"]["difference"].startswith("not computed"))
        self.assertTrue(items["by"]["difference"].startswith("unknown"))
        self.assertIn("declaration:zero_with_1_unknown", rep["ilang_audit_record"])

    def test_declaration_nonzero_when_record_or_mode_differs(self):
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(CHAIN, MANIFEST + b"x"))
        self.assertEqual(len(sb["declaration"]["nonzero"]), 1)
        self.assertTrue(sb["declaration"]["nonzero"][0].startswith("record="))
        self.assertIn("no verdict on anyone", sb["declaration"]["note"])
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(CHAIN.replace("M:M2", "M:M1"), MANIFEST))
        self.assertIn("M=M1", sb["declaration"]["nonzero"])

    def test_exits_record_not_shown_or_absent(self):
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(CHAIN))
        self.assertEqual(sb["declaration"]["nonzero"], [])
        self.assertTrue(any(u.startswith("record=") for u in sb["declaration"]["unknown"]))
        absent = CHAIN.replace(CHAIN[CHAIN.index("record:") + 7:CHAIN.index("|conf:confirmed")], "absent")
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(absent, MANIFEST))
        rec = [i for i in sb["declaration"]["items"] if i["stated"] == "record=absent"][0]
        self.assertTrue(rec["difference"].startswith("unknown: ask the author why the chain says absent"))
        rep = audit_text(self.ESL)
        sb = subtraction(rep, verify_chain(absent))
        rec = [i for i in sb["declaration"]["items"] if i["stated"] == "record=absent"][0]
        self.assertTrue(rec["difference"].startswith("exit"))

    def test_broken_chain_is_broken_not_zero(self):
        prose = verify_chain(CHAIN.replace("::FACT{key:authorship", "This is not a FACT line {key:authorship"), MANIFEST)
        rep = audit_text(self.ESL, chain=prose)
        sb = subtraction(rep, prose)
        self.assertFalse(prose["intact"])
        self.assertTrue(sb["declaration"]["note"].startswith("chain broken:"))
        self.assertIn("declaration:broken", rep["ilang_audit_record"])
        marks = {i["stated"]: i["mark"] for i in sb["verifier"]["items"]}
        self.assertEqual(marks["declaration matches the @DECLARATION form of PAPER-CHAIN 1.1: no"], "verified")
        three = verify_chain(CHAIN.rsplit(chr(10), 2)[0] + chr(10), MANIFEST)  # JUDGE block short one line
        rep = audit_text(self.ESL, chain=three)
        sb = subtraction(rep, three)
        marks = {i["stated"]: i["mark"] for i in sb["verifier"]["items"]}
        self.assertEqual(marks["judge block matches the JUDGE v5.0 schema: no"], "verified")
        self.assertEqual(marks["mode consistency"], "unknown")
        self.assertIn("declaration:broken", rep["ilang_audit_record"])

    def test_empty_manifest_is_not_shown(self):
        r = verify_chain(CHAIN, b"")
        self.assertTrue(r["intact"])
        self.assertFalse(r["record"]["shown"])


if __name__ == "__main__":
    unittest.main()

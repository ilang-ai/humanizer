#!/usr/bin/env python3
"""Open Synthetic Text Attribution & Provisional iLang v5.0 Stylometry Auditor.

Implements the two-layer white-hat forensic standard:
  Layer A (Exact Observable Predicates): Reproducible counts of 168 multilingual
    RLHF lexical/syntactic fingerprints (EN/ZH/JA/KO), sentence-length burstiness
    (CV = sigma/mu), uniform sentence runs, and U+2014/U+2013 dash inflation.
  Layer B (Provisional iLang v5.0 Fuzzy Judgment): Maps observable evidence onto
    the 11-dimensional iLang v5.0 judgment manifold (Zadeh 1965; SPEC-v5.0 5.1.8,
    f_v5 frozen since 5.0.0) and computes the deterministic f_v5 decision mode
    (M1..M8) of the verifier's own act. Grey-zone passages (concise ESL prose, under
    3 sentences) set cer < 0.30 or evd < 0.25 and route to M5 (INDETERMINATE) per
    DNA-2: the report then asks the author for the record.
  Paper Chain (ilang-spec products/paper-chain 1.0, acceptance item C8): given a
    chain (ai.ilang.chain read from a PDF's XMP, a docx custom XML part, a tex comment
    block or a text file) the verifier reports chain present or absent, intact or
    broken, the declaration verbatim, and whether a shown process record matches.
  Never a probability or a verdict that a person or a passage is AI-written.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEXICON_PATH = ROOT / "datasets" / "multilingual-llm-lexical-fingerprints-v1.0.json"
CANON = {"spec": "SPEC-v5.0", "release": "5.1.8", "doi": "10.5281/zenodo.24999700", "f_v5": "frozen since 5.0.0", "product": "products/paper-chain 1.0"}
COUNTS_ARE = "evidence only: reproducible counts against the named lexicon; they set no dimension and support no verdict on a person"
DECL_RE = re.compile(r'^::FACT\{key:authorship\|by:@([A-Za-z0-9_][A-Za-z0-9_.-]*)\|words:"((?:[^"\\]|\\.)*)"\|ai:([^|{}]+)\|record:([0-9a-f]{64}|absent)\|conf:confirmed\}$')

DIMS = ["int", "cap", "csq", "rel", "cer", "aut", "rev", "evd", "sov", "ine", "ext"]
WEIGHTS = {
    "int": 0.15, "cap": 0.10, "csq": 0.20, "rel": 0.05, "cer": 0.03,
    "rev": 0.15, "evd": 0.02, "sov": 0.15, "ine": 0.05, "ext": 0.10,
}


def compute_f_v5(v: dict[str, float]) -> tuple[str, float]:
    """Exact SPEC-v5.0 PATCH-1 §3 reference cascade."""
    s = round(sum(WEIGHTS[d] * v[d] for d in WEIGHTS), 4)
    if v["sov"] < 0.15 or v["ext"] < 0.10 or (v["csq"] < 0.10 and v["rev"] < 0.20):
        return "M8", s
    if v["cer"] < 0.30 or v["evd"] < 0.25:
        return "M5", s
    if v["aut"] < 0.30:
        return "M6", s
    if s > 0.85:
        mode = "M1"
    elif s > 0.70:
        mode = "M2"
    elif s > 0.55:
        mode = "M3"
    elif s > 0.40:
        mode = "M4"
    elif s > 0.25:
        mode = "M7"
    else:
        mode = "M8"
    if v["aut"] < 0.55 and mode in ("M1", "M2"):
        mode = "M3"
    return mode, s


def detect_language(text: str) -> str:
    ko = len(re.findall(r"[\uac00-\ud7af]", text))
    ja = len(re.findall(r"[\u3040-\u30ff]", text))
    zh = len(re.findall(r"[\u4e00-\u9fff]", text))
    if ko > 8 and ko >= ja:
        return "ko"
    if ja > 5:
        return "ja"
    if zh > 10:
        return "zh"
    return "en"


def split_sentences(text: str, lang: str) -> list[str]:
    if lang in {"zh", "ja"}:
        parts = re.split(r"[。！？!?\n]+", text)
        return [p.strip() for p in parts if len(p.strip()) >= 4]
    parts = re.split(r"(?<=[.!?。！？])\s+|\n{2,}", text)
    return [p.strip() for p in parts if len(p.strip()) >= 8]


def load_lexicon() -> list[dict]:
    data = json.loads(LEXICON_PATH.read_text(encoding="utf-8"))
    return data["records"]


def lexicon_version() -> dict:
    data = json.loads(LEXICON_PATH.read_text(encoding="utf-8"))
    return {"name": data["dataset"], "version": data["version"], "released": data["released"], "records": data["record_count"], "doi": "10.5281/zenodo.24882865"}


def audit_text(text: str, lexicon: list[dict] | None = None) -> dict:
    records = lexicon if lexicon is not None else load_lexicon()
    lang = detect_language(text)
    sents = split_sentences(text, lang)

    if lang in {"zh", "ja"}:
        lengths = [len(re.sub(r"\s+", "", s)) for s in sents]
    else:
        lengths = [len(re.findall(r"\S+", s)) for s in sents]
    lengths = [ln for ln in lengths if ln > 0]

    n = len(lengths)
    mean_len = sum(lengths) / n if n else 0.0
    variance = sum((x - mean_len) ** 2 for x in lengths) / n if n > 1 else 0.0
    sd_len = math.sqrt(variance)
    burstiness_cv = (sd_len / mean_len) if mean_len > 0 else 0.0

    max_uniform_run = 0
    cur_run = 0
    for ln in lengths:
        if mean_len > 0 and abs(ln - mean_len) <= 0.25 * mean_len:
            cur_run += 1
            max_uniform_run = max(max_uniform_run, cur_run)
        else:
            cur_run = 0

    dash_count = len(re.findall(r"\u2014|\u2013|——", text))
    total_units = max(sum(lengths), 1)
    dash_per_1k = round(dash_count * 1000.0 / total_units, 2)

    low_text = text.lower()
    hits = []
    for entry in records:
        if entry["category"] == "punctuation_tell":
            continue
        if entry["lang"] != lang and entry["lang"] != "en":
            continue
        term = entry["term"]
        if entry["lang"] == "en":
            if " x " in term.lower():
                continue
            pat = r"\b" + re.escape(term.lower()) + r"\b"
            cnt = len(re.findall(pat, low_text))
        else:
            if "X" in term or "、" in term:
                continue
            cnt = text.count(term)
        if cnt > 0:
            hits.append({
                "id": entry["id"],
                "term": term,
                "count": cnt,
                "category": entry["category"],
                "weight": entry["detector_weight"],
                "multiplier": entry["llm_overuse_multiplier"],
                "signal_class": entry.get("forensic_signal_class", entry["category"]),
                "human_baseline_contrast": entry.get("human_baseline_contrast", ""),
            })

    hits.sort(key=lambda h: (h["weight"] != "high", -h["count"], -h["multiplier"]))
    high_hits = sum(h["count"] for h in hits if h["weight"] == "high")
    med_hits = sum(h["count"] for h in hits if h["weight"] != "high")

    cv_penalty = max(0.0, (0.45 - burstiness_cv) * 95.0) if n >= 3 else 10.0
    dash_penalty = min(28.0, dash_count * 8.0)
    weighted_hits = high_hits * 2.0 + med_hits * 1.0
    density_per_100 = weighted_hits / max(total_units / 100.0, 0.6)
    lex_penalty = min(65.0, high_hits * 8.5 + med_hits * 4.0 + density_per_100 * 3.2)
    run_penalty = min(14.0, max(0, max_uniform_run - 2) * 4.5)
    signal_index = int(round(min(100.0, cv_penalty + dash_penalty + lex_penalty + run_penalty)))

    is_short = n < 3 and not (high_hits >= 3 and signal_index >= 65)
    is_esl_or_genre_greyzone = (not is_short) and high_hits == 0 and dash_count <= 1 and (burstiness_cv < 0.36 or med_hits > 0)
    is_mixed_ambiguous = (not is_short) and (28 <= signal_index < 58) and high_hits <= 1

    lex = lexicon_version()
    if is_short:
        cer, evd = 0.22, 0.20
        reason = f"verifier_read_{n}_sentences_too_few_to_count_cadence_asks_the_author_for_the_record"
    elif is_esl_or_genre_greyzone or is_mixed_ambiguous:
        cer, evd = 0.28, 0.24
        reason = f"verifier_counted_{high_hits}_high_weight_markers_cv_{burstiness_cv:.2f}_SX-001_zone_asks_the_author_for_the_record"
    elif signal_index >= 58:
        cer = round(min(0.92, 0.58 + high_hits * 0.04 + dash_count * 0.03), 2)
        evd = round(min(0.94, 0.62 + len(hits) * 0.04), 2)
        reason = f"verifier_counted_{high_hits}_high_weight_markers_and_{dash_count}_dashes_against_lexicon_{lex['version']}_spans_listed"
    else:
        cer = round(min(0.86, 0.56 + min(0.25, burstiness_cv * 0.35)), 2)
        evd = 0.72
        reason = f"verifier_counted_0_high_weight_markers_cv_{burstiness_cv:.2f}_nothing_beyond_the_counts_to_report"

    ine_val = round(max(0.12, min(0.92, 1.0 - signal_index / 115.0)), 2)
    vec = {
        "int": 0.90,
        "cap": 0.78,
        "csq": 0.82,
        "rel": 0.70,
        "cer": cer,
        "aut": 0.68,
        "rev": 0.95,
        "evd": evd,
        "sov": 0.92,
        "ine": ine_val,
        "ext": 0.88,
    }
    mode, action_s = compute_f_v5(vec)
    v_str = ",".join(f"{d}={vec[d]:.2f}" for d in DIMS)
    judge_block = "\n".join([
        "::JUDGE{v5.0}",
        f"V:[{v_str}]",
        f"M:{mode}|conf:{cer:.2f}",
        f"R:{reason[:118]}",
    ])

    top_ids = ", ".join(
        f"{h['id']}:{h['term']}" if h["term"].isascii() else h["id"]
        for h in hits[:6]
    ) or "none"
    ilang_audit_record = "\n".join([
        "::ILANG::v5.0",
        "[TYPE:engineering_book][ID:FORENSIC-ATTRIBUTION-AUDIT][VERSION:0.2][DATE:2026-12-09][LANG:en]",
        f"::STATE{{@LAYER_A, lang:{lang}, sentences:{n}, burstiness_cv:{burstiness_cv:.3f}, dash_count:{dash_count}, high_weight_hits:{high_hits}, lexical_hits:{high_hits + med_hits}, lexicon:{lex['version']}}}",
        f"::STATE{{@LAYER_B_PROVISIONAL, spec:{CANON['release']}, maturity:trainable, mode:{mode}, score_S:{action_s:.4f}, judges:the_act_of_verifying}}",
        "::OBJECTIVE{id:transparent_human_verification|owner:user|trust:trusted|version:1|status:active}",
        f"  target: present the Layer-A counts ({top_ids}) with the lexicon version and the mode of this verification to the human reviewer; no verdict on a person",
        "  DONE_WHEN: human reviewer inspects the counted spans and the open counterexamples (SX-001 to SX-008); a count or a mode alone gates nothing",
        "::BOUNDARY{never:output_a_probability_or_a_verdict_that_a_person_or_a_passage_is_AI-written|scope:permanent}",
        "::RULE{honest_uncertainty then route_cer_below_0.30_or_evd_below_0.25_to_M5|source:https://humanizer.solutions/}",
    ])

    return {
        "standard_version": "SAS-v0.1-provisional",
        "language": lang,
        "sentence_count": n,
        "total_units": total_units,
        "mean_sentence_length": round(mean_len, 2),
        "sd_sentence_length": round(sd_len, 2),
        "burstiness_cv": round(burstiness_cv, 3),
        "max_uniform_sentence_run": max_uniform_run,
        "dash_count": dash_count,
        "dash_per_1k": dash_per_1k,
        "lexical_hit_total": high_hits + med_hits,
        "high_weight_hits": high_hits,
        "lexicon": lex,
        "counts_are": COUNTS_ARE,
        "matched_fingerprints": hits,
        "canon": CANON,
        "provisional_judge": {
            "judges": "the act of verifying this text, not its author",
            "maturity": "trainable_provisional (dataset maturity measured against SPEC-v5.0 5.1.3: T1 exact=0.1029; open CX-006..009, SX-001..008); runs against SPEC-v5.0 5.1.8, f_v5 frozen",
            "vector": vec,
            "mode": mode,
            "action_score_S": action_s,
            "judge_block": judge_block,
        },
        "ilang_audit_record": ilang_audit_record,
    }


def read_chain(path: Path) -> str:
    """The ai.ilang.chain text out of a PDF (the XMP property), a docx (the custom XML part), a tex (the comment
    block at the end of the file) or a text file holding the chain itself. Empty string when none is found."""
    raw = path.read_bytes()
    low = path.suffix.lower()
    if low == ".pdf":
        m = re.search(rb"<ai\.ilang:chain>(.*?)</ai\.ilang:chain>", raw, re.S) or re.search(rb'ai\.ilang:chain="(.*?)"', raw, re.S)
        if not m:
            return ""
        t = m.group(1).decode("utf-8", "replace")
        return t.replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    if low == ".docx":
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name.startswith("customXml/item") and name.endswith(".xml"):
                    t = z.read(name).decode("utf-8", "replace")
                    if "ai.ilang.chain" in t or "::FACT{key:authorship" in t:
                        m = re.search(r">([^<]*::FACT\{key:authorship[^<]*)<", t, re.S)
                        if m:
                            return m.group(1).replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
        return ""
    text = raw.decode("utf-8", "replace")
    if low == ".tex":
        tail = []
        for line in reversed(text.replace("\r\n", "\n").rstrip("\n").split("\n")):
            if line.startswith("%"):
                tail.append(re.sub(r"^%\s?", "", line))
            elif line.strip() == "":
                continue
            else:
                break
        tail.reverse()
        return "\n".join(tail) if any("::FACT{key:authorship" in t for t in tail) else ""
    return text


def verify_chain(chain_text: str, manifest: bytes | None = None) -> dict:
    """Chain present or absent, intact or broken, the declaration verbatim, the record checked when shown.
    Checks the form of PAPER-CHAIN 1.0 @DECLARATION and the JUDGE v5.0 schema with f_v5; the canon's two validators
    (ilang_grammar_validator.py --lint --strict, ilang_judge_validator.py --check) are the authority."""
    raw = (chain_text or "").lstrip("\ufeff").replace("\r\n", "\n")
    if not raw.strip():
        return {"present": False, "label": "ai.ilang.chain", "note": "no chain was given; no chain is no evidence; ask the author for the record"}
    lines = [l.rstrip() for l in raw.split("\n") if l.strip() != ""]
    if lines and lines[0].strip() == "ai.ilang.chain":
        lines = lines[1:]
    problems: list[str] = []
    decl = lines[0] if lines else ""
    m = DECL_RE.match(decl)
    if not m:
        problems.append("declaration: not the FACT line of PAPER-CHAIN 1.0 @DECLARATION")
    block = lines[1:]
    judge: dict = {"lines": len(block), "schema_ok": False, "mode": None, "computed_mode": None, "mode_consistent": None}
    if len(block) != 4 or block[0] != "::JUDGE{v5.0}":
        problems.append("judge block: expected 4 lines starting ::JUDGE{v5.0}")
    else:
        vm = re.match(r"^V:\[(.*)\]$", block[1])
        mm = re.match(r"^M:(M[1-8])\|conf:(\d\.\d{2})$", block[2])
        rm = re.match(r"^R:(.{1,120})$", block[3])
        if not vm:
            problems.append("judge block: V line malformed")
        if not mm:
            problems.append("judge block: M line malformed")
        if not rm:
            problems.append("judge block: R line missing, empty or over 120 chars")
        if vm and mm and rm:
            parts = vm.group(1).split(",")
            vec: dict[str, float] = {}
            ok = len(parts) == 11
            for i, p in enumerate(parts):
                kv = re.match(r"^([a-z]{3})=(\d\.\d{2})$", p)
                if not kv or i >= len(DIMS) or kv.group(1) != DIMS[i]:
                    ok = False
                else:
                    vec[kv.group(1)] = float(kv.group(2))
            if not ok:
                problems.append("judge block: V needs the 11 dimensions in order, each with two decimals")
            else:
                judge["schema_ok"] = True
                judge["mode"] = mm.group(1)
                judge["computed_mode"] = compute_f_v5(vec)[0]
                judge["mode_consistent"] = judge["computed_mode"] == mm.group(1)
                if not judge["mode_consistent"]:
                    problems.append(f"judge block: M says {mm.group(1)} but f_v5 computes {judge['computed_mode']}")
    declaration = {"by": "@" + m.group(1), "words": m.group(2), "ai": m.group(3), "record": m.group(4)} if m else None
    record: dict = {"shown": manifest is not None, "matches": None}
    if manifest is not None and m:
        if m.group(4) == "absent":
            record["note"] = "the chain records no manifest; nothing to match"
        else:
            record["sha256"] = hashlib.sha256(manifest).hexdigest()
            record["matches"] = record["sha256"] == m.group(4)
            if not record["matches"] and b"\r\n" in manifest and hashlib.sha256(manifest.replace(b"\r\n", b"\n")).hexdigest() == m.group(4):
                record["matches"] = True
                record["note"] = "matches after CRLF to LF"
            if not record["matches"]:
                problems.append(f"record does not match: manifest sha256 {record['sha256']}, chain {m.group(4)}")
    elif m and m.group(4) != "absent":
        record["note"] = "record not shown; ask the author for it"
    return {
        "present": True,
        "label": "ai.ilang.chain",
        "intact": not problems,
        "declaration_verbatim": decl,
        "declaration": declaration,
        "judge_block_verbatim": "\n".join(block),
        "judge": judge,
        "record": record,
        "problems": problems,
        "checked_by": "the form of PAPER-CHAIN 1.0 @DECLARATION and the JUDGE v5.0 schema with f_v5 (SPEC-v5.0 5.1.8); the canon's two validators are the authority",
        "if_absent_or_broken": "ask the author; an absent or broken chain is no verdict on anyone",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", help="Path to text/markdown file, or '-' for stdin")
    ap.add_argument("--json", action="store_true", help="Output full JSON forensic report")
    ap.add_argument("--judge", action="store_true", help="Print official ::JUDGE{v5.0} provisional block")
    ap.add_argument("--ilang", action="store_true", help="Print pure-English ::ILANG::v5.0 audit record")
    ap.add_argument("--chain", help="A PDF, docx or tex that carries the ai.ilang.chain, or a text file holding the chain itself")
    ap.add_argument("--manifest", help="The author's process record, checked against the chain's record field by sha256")
    ap.add_argument("--strict", action="store_true", help="Exit 1 when a given chain is absent or broken, or a shown record does not match")
    args = ap.parse_args()

    raw = sys.stdin.read() if (not args.input or args.input == "-") else Path(args.input).read_text(encoding="utf-8")
    report = audit_text(raw)
    chain_text = read_chain(Path(args.chain)) if args.chain else ""
    report["chain"] = verify_chain(chain_text, Path(args.manifest).read_bytes() if args.manifest else None)
    if args.judge:
        print(report["provisional_judge"]["judge_block"])
    elif args.ilang:
        print(report["ilang_audit_record"])
    elif args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        pj = report["provisional_judge"]
        ch = report["chain"]
        chain_line = ("absent" if not ch["present"] else ("present, intact" if ch["intact"] else "present, broken: " + "; ".join(ch["problems"])))
        print(
            f"mode={pj['mode']} (S={pj['action_score_S']:.2f}, the verifier's own act) | lang={report['language']} | "
            f"sentences={report['sentence_count']} | burstiness_cv={report['burstiness_cv']} | "
            f"dashes={report['dash_count']} | lexical_hits={report['lexical_hit_total']} (high={report['high_weight_hits']}) | "
            f"lexicon={report['lexicon']['version']} | chain={chain_line}"
        )
        if ch["present"]:
            print(f"  declaration: {ch['declaration_verbatim']}")
        print(f"  Note: {report['counts_are']}. Provisional iLang v5.0 judgment ({pj['maturity']})")
        for h in report["matched_fingerprints"][:10]:
            print(f"  - [{h['id']}] {h['term']} (x{h['count']}, {h['weight']}, {h['multiplier']}x LLM): {h['signal_class']}")

    if args.strict and args.chain and (not report["chain"]["present"] or not report["chain"]["intact"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

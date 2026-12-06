#!/usr/bin/env python3
"""Open Synthetic Text Attribution & Provisional iLang v5.0 Stylometry Auditor.

Implements the two-layer white-hat forensic standard:
  Layer A (Exact Observable Predicates): Reproducible counts of 168 multilingual
    RLHF lexical/syntactic fingerprints (EN/ZH/JA/KO), sentence-length burstiness
    (CV = sigma/mu), uniform sentence runs, and U+2014/U+2013 dash inflation.
  Layer B (Provisional iLang v5.0 Fuzzy Judgment): Maps observable evidence onto
    the 11-dimensional iLang v5.0 judgment manifold (Zadeh 1965; SPEC-v5.0 5.1.3)
    and computes the deterministic f_v5 decision mode (M1..M8). Grey-zone passages
    (e.g., concise ESL prose or <3 sentences) set cer < 0.30 or evd < 0.25 and
    route honestly to M5 (INDETERMINATE) per DNA-2 rather than fabricating binary
    AI probability scores.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEXICON_PATH = ROOT / "datasets" / "multilingual-llm-lexical-fingerprints-v1.0.json"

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

    if is_short:
        cer, evd = 0.22, 0.20
        verdict_band = "indeterminate_short_sample"
        reason = "Sample under 3 sentences lacks statistical support; DNA-2 routes to M5 indeterminate"
    elif is_esl_or_genre_greyzone or is_mixed_ambiguous:
        cer, evd = 0.28, 0.24
        verdict_band = "indeterminate_grey_zone"
        reason = "Uniform cadence without convergent high-weight RLHF tells (SX-001 ESL/genre grey zone)"
    elif signal_index >= 58:
        cer = round(min(0.92, 0.58 + high_hits * 0.04 + dash_count * 0.03), 2)
        evd = round(min(0.94, 0.62 + len(hits) * 0.04), 2)
        verdict_band = "convergent_synthetic_signature"
        reason = f"Convergent RLHF markers ({high_hits} high-weight hits, {dash_count} dashes); audit spans"
    else:
        cer = round(min(0.86, 0.56 + min(0.25, burstiness_cv * 0.35)), 2)
        evd = 0.72
        verdict_band = "consistent_with_human_baseline"
        reason = f"Zero high-weight RLHF tells and burstiness CV {burstiness_cv:.2f} match human baseline"

    ine_val = round(max(0.12, min(0.92, 1.0 - signal_index / 115.0)), 2)
    vec = {
        "int": 0.90,
        "cap": 0.78,
        "csq": 0.82,
        "rel": 0.70,
        "cer": cer,
        "aut": 0.68 if verdict_band != "convergent_synthetic_signature" else 0.52,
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
        "[TYPE:engineering_book][ID:FORENSIC-ATTRIBUTION-AUDIT][VERSION:0.1][DATE:2026-12-05][LANG:en]",
        f"::STATE{{@LAYER_A, lang:{lang}, sentences:{n}, burstiness_cv:{burstiness_cv:.3f}, dash_count:{dash_count}, signal_index:{signal_index}}}",
        f"::STATE{{@LAYER_B_PROVISIONAL, spec:5.1.3, maturity:trainable, mode:{mode}, score_S:{action_s:.4f}, verdict:{verdict_band}}}",
        "::OBJECTIVE{id:transparent_human_verification|owner:user|trust:trusted|version:1|status:active}",
        f"  target: present observable Layer-A predicates ({top_ids}) and provisional Layer-B mode {mode} to human reviewer without fabricating binary AI percentages",
        "  DONE_WHEN: human reviewer inspects flagged spans and open counterexamples (SX-001 to SX-008) before drawing attribution conclusions",
        "::BOUNDARY{never:fabricate_binary_ai_certainty_or_disguise_synthetic_authorship|scope:permanent}",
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
        "matched_fingerprints": hits,
        "synthetic_signal_index": signal_index,
        "stylometric_risk_score": signal_index,
        "verdict_band": verdict_band,
        "provisional_judge": {
            "maturity": "trainable_provisional (SPEC-v5.0 5.1.3; T1 exact=0.1029; open CX-006..009, SX-001..008)",
            "vector": vec,
            "mode": mode,
            "action_score_S": action_s,
            "judge_block": judge_block,
        },
        "ilang_audit_record": ilang_audit_record,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", nargs="?", help="Path to text/markdown file, or '-' for stdin")
    ap.add_argument("--json", action="store_true", help="Output full JSON forensic report")
    ap.add_argument("--judge", action="store_true", help="Print official ::JUDGE{v5.0} provisional block")
    ap.add_argument("--ilang", action="store_true", help="Print pure-English ::ILANG::v5.0 audit record")
    ap.add_argument("--strict", action="store_true", help="Exit 1 if convergent synthetic signature detected")
    args = ap.parse_args()

    raw = sys.stdin.read() if (not args.input or args.input == "-") else Path(args.input).read_text(encoding="utf-8")
    report = audit_text(raw)
    if args.judge:
        print(report["provisional_judge"]["judge_block"])
    elif args.ilang:
        print(report["ilang_audit_record"])
    elif args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        pj = report["provisional_judge"]
        print(
            f"[{report['verdict_band']}] mode={pj['mode']} (S={pj['action_score_S']:.2f}) | "
            f"signal_index={report['synthetic_signal_index']}/100 | lang={report['language']} | "
            f"sentences={report['sentence_count']} | burstiness_cv={report['burstiness_cv']} | "
            f"dashes={report['dash_count']} | lexical_hits={report['lexical_hit_total']} (high={report['high_weight_hits']})"
        )
        print(f"  Note: Provisional iLang v5.0 judgment ({pj['maturity']})")
        for h in report["matched_fingerprints"][:10]:
            print(f"  - [{h['id']}] {h['term']} (x{h['count']}, {h['weight']}, {h['multiplier']}x LLM): {h['signal_class']}")

    if args.strict and report["verdict_band"] == "convergent_synthetic_signature":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

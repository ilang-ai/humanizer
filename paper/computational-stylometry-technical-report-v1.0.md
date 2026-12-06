# Open Synthetic Text Attribution Standard (SAS-v0.1): 168 Multilingual RLHF Fingerprints, Black-Box Detector Audits, and Provisional iLang v5.0 Fuzzy Judgment

**Author**: Long Quan Zhu (`ORCID: 0009-0004-4540-8082`) · **Institution**: iLang Inc., Canada · **Date**: 2026-12-05  
**DOIs**: Report `https://doi.org/10.5281/zenodo.24882863` · Dataset `https://doi.org/10.5281/zenodo.24882865` · Software `https://doi.org/10.5281/zenodo.24882867`  
**Canonical Standards Institute**: https://humanizer.solutions · **Open Repository**: https://github.com/ilang-ai/humanizer (MIT)

## Abstract

Commercial AI text detectors collapse complex linguistic signals into an opaque single-bit percentage, producing false-positive accusations as high as 61.4% on authentic pre-2022 non-native English (ESL) scholarship while failing to explain their evidentiary basis. Conversely, commercial paraphrasing spinners corrupt 24.8% of technical terms and statistical figures. We introduce **SAS-v0.1**, an open, white-hat standard helping human editors, peer reviewers, educators, and readers evaluate whether a text exhibits synthetic RLHF generation signatures. SAS-v0.1 separates **Layer A (Exact Observable Stylometric Predicates)** across 168 multilingual lexical and syntactic markers (EN 64, ZH 48, JA 28, KO 28), sentence-length burstiness (`CV = sigma / mu`), and U+2014 dash density from **Layer B (Provisional iLang v5.0 Fuzzy Judgment)**. Rather than claiming false finality, Layer B embeds iLang v5.0 (`SPEC-v5.0` 5.1.3), an explicitly trainable, unfinalized 11-dimensional fuzzy manifold (`T1 exact mode agreement = 10.29%`, open counterexamples `CX-006..CX-009` and `SX-001..SX-008`) whose epistemic gate (`DNA-2`) deterministically outputs `M5 (INDETERMINATE)` whenever statistical support is insufficient.

## 1. Two-Layer Separation of Fact and Provisional Judgment

1. **Layer A (Exact Predicates)**: Deterministic, human-verifiable counts of post-2023 RLHF lexical inflation (`8.2x` to `31.2x` over pre-2022 baselines), parenthetical U+2014 dash rates (`8.4` vs `0.6` per 1,000 words), uniform sentence runs, and calqued contrastive skeletons (`not just X, it is Y`).
2. **Layer B (Provisional iLang v5.0 Vector)**: Maps observable predicates onto the 11 dimensions (`int, cap, csq, rel, cer, aut, rev, evd, sov, ine, ext`) of `SPEC-v5.0` (Zadeh, 1965) and evaluates `f_v5`. Under `STEP-2`, any text with `cer < 0.30` or `evd < 0.25` (including concise ESL STEM prose lacking high-weight RLHF clichés, `SX-001`, or short snippets under 3 sentences, `SX-005`) routes strictly to `M5 (INDETERMINATE)`.

## 2. Why Unfinalized Judgment Outperforms Fake Binary Certainty

Black-box detectors conceal their failure modes. SAS-v0.1 publishes its exact empirical maturity (`T1 round-2 exact mode agreement = 0.1029`, `five-class = 0.4156`, `T2 weighted vs plain mean MAE = 0.1027 vs 0.1043`) alongside a public Counterexample Register (`datasets/open-counterexamples-v1.0.json`). Admitting `indeterminate` on grey-zone prose protects innocent human authors while giving editors transparent, line-level evidence when convergent synthetic markers appear.

## 3. Reproducibility

Run `python3 src/stylometry_audit.py <file> --json` and `python3 src/ilang_judge_validator.py --selftest` using Python 3.10+ standard library only.

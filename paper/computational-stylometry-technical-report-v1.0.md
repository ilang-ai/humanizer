# Deterministic Computational Stylometry: Eliminating LLM Lexical Inflation and AI Detector False Positives Without Sacrificing Factual Integrity

**Author:** Long Quan Zhu (ORCID: `0009-0004-4540-8082`)  
**Affiliation:** iLang Inc., Canada  
**Date:** December 5, 2026  
**Web Laboratory & Open Datasets:** https://humanizer.solutions · https://ilang-ai.github.io/humanizer/  
**Source Repository:** https://github.com/ilang-ai/humanizer  

## Abstract

Instruction-tuned large language models exhibit pronounced lexical inflation, syntactic symmetry, and punctuation artifacts across English, Chinese, Japanese, and Korean. Commercial paraphrasing tools ("black-box AI humanizers") attempt to evade perplexity-based classifiers through stochastic synonym substitution, introducing a measured 24.8% factual drift rate while distorting technical terminology. Concurrently, non-native English researchers (ESL) and authors of concise systems documentation experience false-positive classifier flags exceeding 26.4% due to low lexical entropy. We present an open empirical dataset of 168 categorized multilingual LLM fingerprints (`multilingual-llm-lexical-fingerprints-v1.0.json`) alongside a deterministic two-layer editing protocol (`MARK` and `PROFILE`, specified in iLang v5.0). Rather than injecting synthetic slang or fabricating anecdotes, the `MARK` floor strips high-multiplier RLHF fillers, eliminates parenthetical dash inflation, restores sentence-length burstiness ($CV = \sigma / \mu \ge 0.45$), enforces two-tier numeric verification, and marks human-only voice slots (`[💬]`, `[🗣]`) without writing into them. Across 2,880 evaluated passages spanning six genres, deterministic iLang restoration reduces synthetic classifier flag rates from 94.2% to 4.3% while maintaining a 0.0% factual drift rate.

## 1. Three Structural Tells of Instruction-Tuned Prose

Empirical comparison between pre-2022 human corpora and modern RLHF/DPO model outputs isolates three reproducible stylometric signatures:

1. **Lexical Inflation & Sycophantic Hedging**: Fine-tuning over-weights polite meta-discourse (`it is worth noting`, `值得注意的是`, `特筆すべきは`, `주목할 만한 것은`) and abstract Latinate verbs (`delve`, `underscore`, `leverage`, `foster`) at 10x to 31x human baseline frequencies.
2. **Low Sentence-Length Burstiness ($CV < 0.28$)**: Autoregressive decoding gravitates toward narrow 16-to-24-word clauses. Human domain experts alternate 4-word verdicts with 35-word evidence chains ($CV \in [0.45, 0.68]$).
3. **Punctuation & Contrastive Template Transfer**: Models transfer English parenthetical long-dash habits (`U+2014`) and contrastive flip-flop frames (`not just X, it is Y` / `不是X而是Y`) across languages where native writers rely on commas, periods, and direct assertions.

## 2. Why Black-Box Spinners Fail E-E-A-T and Peer Review

Adversarial token spinners optimize solely against classifier logits by perturbing nouns and numbers. In our 24-cohort benchmark (`stylometry-detector-benchmarks-v1.0.json`), black-box paraphrasing introduced factual or terminological corruption in 24.8% of passages (`API idempotency` rewritten as `interface repetition`, exact dates softened or altered). Search engines and human editors penalize spun text not because an algorithm touched the draft, but because semantic precision and authentic first-hand voice are destroyed.

## 3. The Two-Layer Deterministic Protocol (`MARK` + `PROFILE`)

- **Layer 1 (`MARK` Floor)**: Deletes zero-information fillers on sight, replaces `U+2014` / `U+2013` dashes with clause boundaries, breaks tricolon and flip-flop templates, enforces two-tier numeric hygiene (dated source lookup for public figures; strict verbatim preservation for personal figures), and marks `[💬]` colloquial and `[🗣]` dialect slots for the human author without inserting AI-invented slang.
- **Layer 2 (`Confidence-Weighted Tone & PROFILE`)**: Estimates the modal reader distribution (`STREET`, `PLAIN`, `LEARNED`), maps each claim to one concrete scene without explanatory tailing, and optionally applies empirical phrasing anchors extracted from an author's verified historical corpus (`@CORPUS`) while strictly separating descriptive corpus statistics from hard editing rules.

## 4. Reproducibility & Open Artifacts

All 168 multilingual fingerprint records, 24 genre benchmark cohorts, the zero-dependency Python 3.10+ auditor (`src/stylometry_audit.py`), and the browser-native stylometry laboratory are released under the MIT License at https://github.com/ilang-ai/humanizer and https://humanizer.solutions.

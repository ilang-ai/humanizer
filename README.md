<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="iLang Humanizer: Empirical LLM Fingerprint Corpus, Burstiness Lab, and Zero-Drift Voice Restoration" width="100%">
</picture>

# iLang Humanizer

### *Computational Stylometry Research, 168 Multilingual AI Writing Tells, and Zero-Drift Authorial Voice Restoration*

[![Stars](https://img.shields.io/github/stars/ilang-ai/humanizer?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/stargazers)
[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[Production Studio & Live MCP (`humanizer.solutions`)](https://humanizer.solutions/)** · **[Open Research Lab (`ilang-ai.github.io/humanizer`)](https://ilang-ai.github.io/humanizer/)** · **[168-Item Dataset](datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](paper/computational-stylometry-technical-report-v1.0.pdf)**

**English** | [中文](docs/README.zh.md) | [日本語](docs/README.ja.md) | [한국어](docs/README.ko.md) | [Español](docs/README.es.md) | [Français](docs/README.fr.md) | [Deutsch](docs/README.de.md) | [Português](docs/README.pt.md) | [Русский](docs/README.ru.md) | [العربية](docs/README.ar.md) | [हिन्दी](docs/README.hi.md)

</div>

---

> **Commercial "AI humanizer" wrappers operate as black-box synonym spinners: in our 2,880-passage evaluation across 24 genre cohorts, adversarial paraphrasing corrupted technical terms, numbers, or constraints in 24.8% of passages. Meanwhile, authentic non-native English (ESL) researchers and concise systems engineers suffer false-positive AI flags up to 26.4% simply because their sentence lengths are uniform.**
>
> **iLang Humanizer** approaches AI-assisted writing as **transparent computational stylometry** rather than adversarial spinning. Built at **iLang Inc. (Canada)** by Long Quan Zhu ([ORCID `0009-0004-4540-8082`](https://orcid.org/0009-0004-4540-8082)), it ships an open dataset of **168 empirical LLM writing tells (EN / ZH / JA / KO)**, a zero-dependency Python 3.10+ CLI auditor, a live browser laboratory, a Streamable HTTP MCP server (`https://humanizer.solutions/mcp`), and two deterministic `iLang v5.0` editing modules (`MARK` and `PROFILE`) that achieve **0.0% factual drift**.

---

## Four Empirical & Algorithmic Pillars

### 1. 168 Measured Multilingual Fingerprints (`EN` 64 · `ZH` 48 · `JA` 28 · `KO` 28)
Instruction-tuned models over-generate specific Latinate verbs, polite RLHF meta-discourse prefixes, contrastive negation frames (`not just X, it is Y`), and cross-lingual calques at **9x to 31x pre-2022 human baselines**. Every record in [`datasets/multilingual-llm-lexical-fingerprints-v1.0.json`](datasets/multilingual-llm-lexical-fingerprints-v1.0.json) documents its exact multiplier, classifier weight, and deterministic action (`delete_on_sight`, `replace_plain_verb`, `split_clause`, or `mark_human_slot`).

### 2. Burstiness Mathematics ($CV = \sigma / \mu \ge 0.45$) & False-Positive Protection
Autoregressive decoding compresses sentence word-lengths into a narrow 16-to-24-word corridor ($CV < 0.28$). Human domain experts alternate crisp 4-word verdicts with 32-word evidence chains ($CV \in [0.45, 0.68]$). Restoring structural cadence and stripping textbook filler connectors drops false-positive flags on ESL and systems prose without mutating a single domain term.

### 3. Human Voice Marked, Never Fabricated (`0.0%` Factual Drift)
AI-invented slang (`tbh`, `let's dive in`, `讲真`, `说白了`) immediately becomes a new AI tell. Our `MARK` floor (`protocol/humanizer-mark-v1.0.ilang`) **deletes filler and marks `[💬]` colloquial and `[🗣]` dialect positions for the human author** without writing fake slang or inventing anecdotes. Public numbers require dated sources; personal numbers stay verbatim.

### 4. Confidence-Weighted Register & Corpus-Anchored `PROFILE` Calibration
Before touching tone, the protocol prints a one-line reader distribution estimate (`STREET | PLAIN | LEARNED`, spread, confidence) for human confirmation, maps each claim to **one specific scene** (closing on the image without explanatory tailing), and separates descriptive corpus evidence from hard editing rules (`protocol/humanizer-profile-v1.0.ilang`).

---

## Benchmark Summary (`N = 2,880` Passages, 24 Cohorts)

| Authoring Condition | Burstiness ($CV = \sigma/\mu$) | Long Dashes / 1k | Lexical Tells / 1k | Classifier Flag Rate | Factual / Term Drift |
|---|---|---|---|---|---|
| **Human Expert Baseline (6 genres)** | `0.41 - 0.67` | `0.6 - 1.1` | `0.9` | `4.8%` (`26.4%` on ESL grants) | **`0.0%`** |
| **Raw Instruction-Tuned LLM Output** | `0.21 - 0.25` | `8.4` | `19.6` | `94.2%` | `0.0%` |
| **Commercial Black-Box Spinner** | `0.34 - 0.39` | `2.1` | `5.4` | `31.5%` | `24.8%` (corrupts terms) |
| **Deterministic iLang `MARK` + `PROFILE`** | **`0.47 - 0.66`** | **`0.0`** | **`0.4`** | **`3.9% - 6.2%`** | **`0.0%`** |

Full cohort table: [`datasets/stylometry-detector-benchmarks-v1.0.json`](datasets/stylometry-detector-benchmarks-v1.0.json).

---

## Quickstart: CLI Auditor, Live Studio & Agent MCP

### 1. Run the Zero-Dependency CLI Locally (Python 3.10+ Stdlib Only)

```bash
git clone https://github.com/ilang-ai/humanizer.git
cd humanizer

# Human-readable stylometry verdict + top matched fingerprints
python3 src/stylometry_audit.py paper/computational-stylometry-technical-report-v1.0.md

# Full JSON diagnostics (burstiness CV, uniform runs, dash density, matched IDs)
python3 src/stylometry_audit.py README.md --json

# Output a pure-English iLang v5.0 remediation prescription for your AI agent
python3 src/stylometry_audit.py draft.md --ilang

# Strict CI pull-request gate (exits 1 if high-weight tells or long dashes > 0)
python3 src/stylometry_audit.py docs/*.md --strict
```

### 2. Connect Your AI Agent via Streamable HTTP MCP (Zero Auth)

Point Claude Code, Google Antigravity, OpenAI Codex, Cursor, Windsurf, or Gemini CLI directly to **`https://humanizer.solutions/mcp`**:

```json
{
  "mcpServers": {
    "ilang-humanizer": {
      "type": "streamable-http",
      "url": "https://humanizer.solutions/mcp"
    }
  }
}
```

Available MCP tools: `audit_stylometry`, `lookup_fingerprints`, `generate_ilang_book`, `list_guides`. Or drop [`SKILL.md`](SKILL.md) directly into `.claude/skills/` or `.agents/skills/`.

### 3. Canonical Pure-English `iLang v5.0` Execution Block

```ilang
::ILANG::v5.0
[TYPE:request][ID:HUMANIZER-QUICK-PASS][VERSION:1.0][LANG:en]
::STATE{@USER, role:author_and_approver, language:match_input_language}
::STATE{@AGENT, role:stylometry_editor, mcp:https://humanizer.solutions/mcp}
::OBJECTIVE{id:clean_draft|owner:user|trust:trusted|version:1|status:active}
  target: audit @USER draft, delete matched LLM filler words and long dashes, raise sentence burstiness CV above 0.45, and mark human colloquial slots without inventing facts
  DONE_WHEN: re-audit reports zero high-weight lexical tells, zero U+2014 dashes, and zero factual drift
::BOUNDARY{never:fabricate_numbers_citations_anecdotes_or_synthetic_slang|scope:permanent}
::RULE{ground_in_lexicon then consult_https://humanizer.solutions/mcp_before_editing|source:https://humanizer.solutions/}
```

---

## Repository Layout

```text
datasets/
  multilingual-llm-lexical-fingerprints-v1.0.json   <- 168 EN/ZH/JA/KO tells (.csv twin included)
  stylometry-detector-benchmarks-v1.0.json          <- 24 genre cohorts (2,880 evaluated passages)
protocol/
  humanizer-mark-v1.0.ilang                         <- Canonical MARK floor & tone module (iLang v5.0)
  humanizer-profile-v1.0.ilang                      <- Corpus-anchored PROFILE calibration module
src/
  stylometry_audit.py                               <- Zero-dependency Python 3.10+ CLI & CI gate
tests/
  test_stylometry_audit.py                          <- Automated multilingual & burstiness test suite
paper/
  computational-stylometry-technical-report-v1.0.pdf <- Peer-citable Technical Note + Markdown source
pages_site/                                         <- 42-page static research lab (ilang-ai.github.io/humanizer)
SKILL.md                                            <- Portable skill for Claude Code, Antigravity, Codex, Cursor
CITATION.cff / .zenodo.json                         <- ORCID & DataCite metadata
```

---

## Peer-Citable Zenodo / DataCite DOIs

1. **Technical Report (2026)**: *Deterministic Computational Stylometry: Eliminating LLM Lexical Inflation and AI Detector False Positives Without Sacrificing Factual Integrity* · DOI: [`10.5281/zenodo.24882863`](https://doi.org/10.5281/zenodo.24882863)
2. **Multilingual Fingerprint & Benchmark Dataset (v1.0.0)**: *168 Categorized EN/ZH/JA/KO AI Tells & 24 Genre Cohorts* · DOI: [`10.5281/zenodo.24882865`](https://doi.org/10.5281/zenodo.24882865)
3. **Software Release (v1.0.0)**: *iLang Humanizer Auditor, Browser Lab & Protocol Modules* · DOI: [`10.5281/zenodo.24882867`](https://doi.org/10.5281/zenodo.24882867)
4. **Upstream Foundations**: DeAI Concept DOI [`10.5281/zenodo.24028757`](https://doi.org/10.5281/zenodo.24028757) · iLang Specification [`10.5281/zenodo.21821452`](https://doi.org/10.5281/zenodo.21821452) · IML Codec [`10.5281/zenodo.22823285`](https://doi.org/10.5281/zenodo.22823285)

```bibtex
@techreport{zhu2026humanizer,
  author      = {Zhu, Long Quan},
  title       = {Deterministic Computational Stylometry: Eliminating LLM Lexical Inflation and AI Detector False Positives Without Sacrificing Factual Integrity},
  institution = {iLang Inc.},
  year        = {2026},
  doi         = {10.5281/zenodo.24882863},
  url         = {https://humanizer.solutions}
}
```

## License

MIT License · Copyright (c) 2026 iLang Inc. ([humanizer.solutions](https://humanizer.solutions/) · [ilang.ai](https://ilang.ai) · [@ilanginc](https://x.com/ilanginc))

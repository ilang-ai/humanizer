---
name: ilang-humanizer
description: "Computational stylometry audit and deterministic authorial voice restoration (EN/ZH/JA/KO). Measures sentence-length burstiness (CV), flags 168 empirical LLM lexical & punctuation tells, prevents AI detector false positives on technical/ESL prose, and rewrites or marks drafts via pure-English iLang v5.0 MARK and PROFILE modules without fabricating facts."
license: MIT
metadata:
  version: "1.0.0"
  updated: "2026-12-05"
  author: "iLang Inc."
  homepage: "https://humanizer.solutions"
  repository: "https://github.com/ilang-ai/humanizer"
---

# iLang Humanizer Skill

Use this skill whenever the user asks to remove AI tone, audit a draft for LLM writing tells, reduce false-positive AI detector flags ethically, or calibrate an authorial voice profile.

## Deterministic Workflow

1. **Measure First**: Run `python3 src/stylometry_audit.py <file> --json` (or call `POST https://humanizer.solutions/api/v1/audit` / MCP `https://humanizer.solutions/mcp` tool `audit_stylometry`) to quantify burstiness (`CV = sd / mean`), dash density, uniform sentence runs, and exact lexical fingerprint hits across 168 patterns.
2. **Apply `MARK` Floor (`protocol/humanizer-mark-v1.0.ilang`)**:
   - Print the one-line reader distribution estimate (`STREET | PLAIN | LEARNED`, spread, confidence) in the user's language.
   - Delete matched filler phrases, throat-clearing hedges, corporate buzzwords, and chatbot closings on sight.
   - Eliminate all `U+2014` / `U+2013` dashes and `"not X, but Y"` flip-flop templates.
   - Restore burstiness (`CV >= 0.45`) by mixing short declarative judgments with detailed evidence clauses and 2 to 3 real questions.
   - Never invent facts, numbers, citations, or synthetic slang; place `[💬]` / `[🗣]` position markers where only the human author's voice belongs.
3. **Verify**: Re-run `python3 src/stylometry_audit.py <file> --strict` to confirm zero high-weight tells and healthy burstiness before delivering.

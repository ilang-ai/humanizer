<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · Offene Forschung zur Computerstilometrie" width="100%">
</picture>

# iLang Humanizer · Offene Forschung zur Computerstilometrie

### *168 Mehrsprachige LLM-Textmerkmale · Satzlängen-Varianz (CV >= 0.45) · 0.0% Faktenverlust*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | **Deutsch** | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> Kommerzielle Black-Box-Umschreiber verfälschen Fachbegriffe und Zahlen in 24.8% der untersuchten Absätze, während Nicht-Muttersprachler und präzise Systemdokumentationen bis zu 26.4% Fehlalarme bei KI-Detektoren erleiden. iLang Humanizer liefert einen offenen Datensatz mit 168 LLM-Mustern, ein abhängigkeitsfreies Python-CLI, ein Live-Labor (humanizer.solutions) und deterministische iLang-v5.0-Module mit 0.0% Faktenabweichung.

---

## Vier Wissenschaftliche & Technische Säulen

- **168 Gemessene Mehrsprachige Muster**: Quantifiziert RLHF-Füllwörter, Kontrastschablonen und Gedankenstrich-Inflation (9- bis 31-fach über menschlichen Vergleichstexten).
- **Burstiness-Mathematik (CV = sigma / mu >= 0.45)**: Durchbricht monotone Satzlängen durch gezielten Wechsel kurzer Urteile und präziser Belegsätze.
- **Menschliche Stimme Markiert statt Gefälscht (0.0% Drift)**: Entfernt Worthülsen und setzt `[💬]`- sowie `[🗣]`-Marker für den Autor, ohne künstlichen Slang oder Zahlen zu erfinden.
- **Evidenzbasierte `PROFILE`-Kalibrierung**: Schätzt zuerst das Leserregister und nutzt echte Textanker aus dem eigenen Archiv.

---

## CLI & MCP Quickstart

```bash
git clone https://github.com/ilang-ai/humanizer.git
cd humanizer
python3 src/stylometry_audit.py README.md --json
python3 src/stylometry_audit.py draft.md --ilang
python3 src/stylometry_audit.py docs/*.md --strict
```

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

## Zenodo / DataCite DOIs & License

- **Technical Report**: [`10.5281/zenodo.24882863`](https://doi.org/10.5281/zenodo.24882863)
- **Multilingual Dataset (168 items + 24 cohorts)**: [`10.5281/zenodo.24882865`](https://doi.org/10.5281/zenodo.24882865)
- **Software Archive (v1.0.0)**: [`10.5281/zenodo.24882867`](https://doi.org/10.5281/zenodo.24882867)
- **Full English Specification**: [README.md](../README.md) · **License**: MIT · [iLang Inc.](https://ilang.ai) ([@ilanginc](https://x.com/ilanginc))

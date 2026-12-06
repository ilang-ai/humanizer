<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · 計算文体論と AI 文体除去オープン研究基盤" width="100%">
</picture>

# iLang Humanizer · 計算文体論と AI 文体除去オープン研究基盤

### *日・英・中・韓 168 項目の LLM 語彙指紋データセット・文長変動係数（CV >= 0.45）・事実改変ゼロの文体復元*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | [中文](README.zh.md) | **日本語** | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> 商用のブラックボックス言い換えツールは類義語の無作為置換により 24.8% の確率で専門用語や数値を破壊します。一方、非英語話者の論文や簡潔な技術文書は文長が均一なだけで最大 26.4% の誤検知を受けます。iLang Humanizer は透明な計算文体論アプローチを採用し、168件の多言語指紋データセット、標準ライブラリのみの Python 監査 CLI、ライブ実験室（humanizer.solutions）、および事実改変率 0.0% の iLang v5.0 プロトコルを公開しています。

---

## 4つの研究的・技術的支柱

- **168件の多言語 LLM 指紋データセット（英64・中48・日28・韓28）**：「特筆すべきは」「〜と言えるでしょう」等の翻訳調表現や長ダッシュの過剰出現倍率（人間の 9〜31 倍）を定量化。
- **文長バースト性の数理回復（CV = sigma / mu >= 0.45）**：単調な文長リズムを短い結論と具体的な根拠文の対比へ再構成し、ESL 論文や API 文書の誤検知を解消。
- **人間の声はマークし偽造しない（事実ドリフト 0.0%）**：AI 造語のスラングを挿入せず、`[💬]` と `[🗣]` で著者自身の言葉が入る位置のみを示し数値と用語を厳格に保護。
- **読者推定重み付けと `PROFILE` コーパス較正**：読者層（STREET / PLAIN / LEARNED）を1行目に提示し、過去の実執筆コーパスから抽出した文体アンカーを安全に適用。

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

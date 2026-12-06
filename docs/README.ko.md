<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · 계산 문체학 및 AI 문체 교정 오픈 리서치" width="100%">
</picture>

# iLang Humanizer · 계산 문체학 및 AI 문체 교정 오픈 리서치

### *한·영·중·일 168개 LLM 어휘 지문 데이터셋 · 문장 길이 변동계수(CV >= 0.45) 복원 · 사실 왜곡 0.0%*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | **한국어** | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> 상용 블랙박스 패러프레이징 도구는 무작위 유의어 치환으로 인해 평가 지문의 24.8%에서 전문 용어와 수치를 훼손합니다. 반면 비원어민 연구자와 간결한 기술 문서는 문장 길이가 균일하다는 이유만으로 최대 26.4%의 억울한 오탐을 겪습니다. iLang Humanizer는 투명한 계산 문체학 데이터셋(168개 항목), 무의존성 Python 감사 CLI, 브라우저 실험실(humanizer.solutions) 및 사실 왜곡 0.0%의 iLang v5.0 프로토콜을 제공합니다.

---

## 4대 핵심 연구 및 엔지니어링 원칙

- **168개 다국어 LLM 지문 데이터셋(영64·중48·일28·한28)**: '주목할 만한 것은', '~라고 할 수 있습니다' 등 번역투 완충구와 대시 남발 빈도(인간 대비 9~31배)를 정량화.
- **문장 리듬 변동계수 복원(CV = sigma / mu >= 0.45)**: 균일한 문장 길이를 짧은 핵심 판단과 구체적 근거 문장의 교차로 재구성하여 오탐률을 낮춤.
- **인간의 목소리는 표시만 하고 위조하지 않음(사실 왜곡 0.0%)**: 가짜 유행어를 넣지 않고 `[💬]` 및 `[🗣]` 위치 마커만 남기며 모든 수치와 도메인 용어를 보존.
- **독자 분포 추정 및 `PROFILE` 코퍼스 보정**: 독자 수준(STREET / PLAIN / LEARNED)을 먼저 추정하고 검증된 과거 작성 글에서 추출한 문체 앵커를 적용.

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

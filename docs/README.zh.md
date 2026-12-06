<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · 计算文体学与去 AI 味开源研究库" width="100%">
</picture>

# iLang Humanizer · 计算文体学与去 AI 味开源研究库

### *168 条中英日韩大模型指纹词实测 · 句长节奏熵（CV >= 0.45）修复 · 零事实篡改还原真人声音*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | **中文** | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | [हिन्दी](README.hi.md)

</div>

---

> 市面上的黑盒洗稿工具靠随机换近义词绕检测，在 2,880 段评测中有 24.8% 把专业术语和真实数字改错；而非英语母语学者与精炼技术文档又因句长整齐遭遇高达 26.4% 的误判。iLang Humanizer 用公开透明的计算文体学替代黑盒洗稿：开源 168 条四语种 AI 指纹词频库、零依赖 Python 审计脚本、在线实验室（humanizer.solutions）与 iLang v5.0 确定性协议，做到 0.0% 事实漂移。

---

## 四大核心科研与工程支柱

- **168 条四语种实测指纹库（英 64 / 中 48 / 日 28 / 韩 28）**：精确量化大模型在过渡套话、伪口语（如中文特定口头禅）、翻案句式与长破折号上相对人类语料 9 至 31 倍的膨胀率。
- **句长变异系数数学修复（CV = sigma / mu >= 0.45）**：打破自回归解码 16 至 24 词的匀速句式牢笼，用短判断句与长证据链交替消除非母语与技术文档误判。
- **只标位置绝不伪造口语（0.0% 事实漂移）**：`MARK` 保底层直接删套话并标出 `[💬]` 口语位与 `[🗣]` 方言位交还真人填写，公共数字查证出处，个人数字原样保留。
- **置信加权读者基调与 `PROFILE` 语料校准**：先输出一行读者分布估计（市井 / 大众 / 高知），单论点映射单一具体画面收口，严格区分语料统计事实与硬规则。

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

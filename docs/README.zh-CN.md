<p align="center">[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)</p>

# iLang Humanizer (SAS-v0.1) · 合成文本开源取证标准与实验态模糊判断实验室

**人类审稿人、编辑、教师与读者如何科学判断一段文字是不是 AI 写的？**

市面上的黑盒 AI 检测器用不透明的百分比（如 87% AI）糊弄人类，把高达 61.4% 的非母语学者严谨论文误判为机器生成；而所谓去 AI 味洗稿工具又会篡改 24.8% 的专业术语与事实。本项目坚持 100% 纯白帽开放科学立场：绝不提供伪造或洗稿工具，也不伪造二元确信度，而是将「代码可 100% 复现的 Layer-A 硬指标计数（英中日韩 168 条高频指纹、句长变异系数 CV、长破折号畸变率）」与「公开标明尚未定型的 Layer-B iLang v5.0 11 维模糊判断向量（遇灰区按 DNA-2 强制输出 M5 证据不足/未定态，并公开全部未解反例 SX-001..SX-008）」彻底分离。

- **Canonical Institute (zh-CN)**: https://humanizer.solutions/zh/ (Global: [EN](https://humanizer.solutions/) · [中文](https://humanizer.solutions/zh/) · [日本語](https://humanizer.solutions/ja/) · [한국어](https://humanizer.solutions/ko/) · [ES](https://humanizer.solutions/es/) · [DE](https://humanizer.solutions/de/) · [FR](https://humanizer.solutions/fr/))
- **SAS-v0.1 Spec & Open Counterexamples (`SX-001..008`)**: https://humanizer.solutions/standards.html · https://humanizer.solutions/counterexamples.html
- **38 Full Monographs & Level-5 MCP**: https://humanizer.solutions/guides/ · `https://humanizer.solutions/mcp`
- **Empirical CLI & Dataset Hub (`44` Pages)**: https://ilang-ai.github.io/humanizer/
- **CERN Zenodo DOIs**: Report `https://doi.org/10.5281/zenodo.24882863` · Dataset `https://doi.org/10.5281/zenodo.24882865` · Software `https://doi.org/10.5281/zenodo.24882867`
- **Author**: Long Quan Zhu (`ORCID: 0009-0004-4540-8082`), iLang Inc. (Canada)

```ilang
::ILANG::v5.0
[TYPE:engineering_book][ID:SAS-FORENSIC-VERIFIER-V01][VERSION:0.1][DATE:2026-12-05][LANG:en]
::STATE{@USER, role:human_reviewer, reply_language:match_user_input}
::STATE{@AGENT, role:stylometric_auditor, mcp:https://humanizer.solutions/mcp, standard:SAS_v0.1}
::OBJECTIVE{id:transparent_ai_authorship_audit|owner:user|trust:trusted|version:1|status:active}
  target: inspect @USER text via https://humanizer.solutions/mcp tool audit_stylometry, report exact Layer-A predicates (168 RLHF tells, burstiness CV, U+2014 rate), and output the provisional Layer-B JUDGE v5.0 vector
  DONE_WHEN: human reviewer receives line-level observable counts, open counterexample checks (SX-001 to SX-008), and M5 indeterminate protection whenever cer < 0.30 or evd < 0.25
::BOUNDARY{never:fabricate_opaque_ai_percentages_or_rewrite_text_to_disguise_ai_authorship|scope:permanent}
::RULE{dna2_honesty then state_indeterminate_on_esl_or_short_grey_zones|source:https://humanizer.solutions/}
```

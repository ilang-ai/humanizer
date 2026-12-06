<p align="center">[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)</p>

# iLang Humanizer (SAS-v0.1) · Norme Ouverte d'Attribution de Texte Synthétique

**Comment vérifier scientifiquement si un texte est généré par une IA sans boîte noire**

Les détecteurs commerciaux opaques produisent jusqu'à 61,4 % de faux positifs sur les chercheurs non anglophones. SAS-v0.1 sépare les prédicats exacts de couche A (168 marqueurs RLHF, burstiness CV, tirets U+2014) du jugement flou provisoire iLang v5.0 de couche B (orientant honnêtement les zones grises vers M5 indéterminé).

- **Canonical Institute (fr)**: https://humanizer.solutions/fr/ (Global: [EN](https://humanizer.solutions/) · [中文](https://humanizer.solutions/zh/) · [日本語](https://humanizer.solutions/ja/) · [한국어](https://humanizer.solutions/ko/) · [ES](https://humanizer.solutions/es/) · [DE](https://humanizer.solutions/de/) · [FR](https://humanizer.solutions/fr/))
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

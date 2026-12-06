<div dir="rtl">

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · أبحاث مفتوحة في القياس الأسلوبي الحاسوبي" width="100%">
</picture>

# iLang Humanizer · أبحاث مفتوحة في القياس الأسلوبي الحاسوبي

### *168 بصمة معجمية متعددة اللغات لنماذج اللغة · استعادة تباين الإيقاع (CV >= 0.45) · صفر انحراف في الحقائق*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | **العربية** | [हिन्दी](README.hi.md)

</div>

---

> تؤدي أدوات إعادة الصياغة التجارية المغلقة إلى تشويه المصطلحات العلمية والأرقام في 24.8% من النصوص المختبرة، بينما يواجه الباحثون غير الناطقين بالإنجليزية ومؤلفو الوثائق التقنية نسبة إنذارات خاطئة تصل إلى 26.4%. يقدم مشروع iLang Humanizer قاعدة بيانات مفتوحة تضم 168 بصمة أسلوبية، وأداة فحص سطر أوامر بلغة Python القياسية، ومختبراً تفاعلياً عبر المتصفح (humanizer.solutions)، ووحدات iLang v5.0 حتمية تحافظ على دقة المعلومات بنسبة 100%.

---

## أربع ركائز علمية وهندسية

- **168 بصمة أسلوبية مقاسة بأربع لغات**: توثيق معدلات تضخم الكلمات الانتقالية والقوالب المتضادة والشرطات الطويلة (9 إلى 31 ضعف الكتابة البشرية).
- **معادلة التنوع الإيقاعي (CV = sigma / mu >= 0.45)**: كسر رتابة الجمل المتساوية عبر المزاوجة بين الأحكام القصيرة وجمل الأدلة التفصيلية.
- **تحديد مواضع الصوت البشري دون تزييف (0.0% انحراف)**: حذف الحشو الآلي ووضع علامات `[💬]` و`[🗣]` للمؤلف البشري دون اختلاق عامية مصطنعة أو أرقام.
- **معايرة `PROFILE` المستندة إلى الأرشيف الحقيقي**: تقدير شريحة القراء أولاً ثم تطبيق البصمات الأسلوبية الموثقة للمؤلف.

---

## CLI & MCP Quickstart

<div dir="ltr">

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
</div>


---

## Zenodo / DataCite DOIs & License

- **Technical Report**: [`10.5281/zenodo.24882863`](https://doi.org/10.5281/zenodo.24882863)
- **Multilingual Dataset (168 items + 24 cohorts)**: [`10.5281/zenodo.24882865`](https://doi.org/10.5281/zenodo.24882865)
- **Software Archive (v1.0.0)**: [`10.5281/zenodo.24882867`](https://doi.org/10.5281/zenodo.24882867)
- **Full English Specification**: [README.md](../README.md) · **License**: MIT · [iLang Inc.](https://ilang.ai) ([@ilanginc](https://x.com/ilanginc))

</div>

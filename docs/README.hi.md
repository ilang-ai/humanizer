<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <img src="../assets/banner-light.svg" alt="iLang Humanizer · कम्प्यूटेशनल स्टाइलोमेट्री और ओपन एआई लेखन शोध" width="100%">
</picture>

# iLang Humanizer · कम्प्यूटेशनल स्टाइलोमेट्री और ओपन एआई लेखन शोध

### *168 बहुभाषी LLM लेखन पैटर्न · वाक्य-लंबाई विविधता (CV >= 0.45) · 0.0% तथ्य विचलन*

[![Studio](https://img.shields.io/badge/studio-humanizer.solutions-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://humanizer.solutions/)
[![Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/humanizer/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/humanizer/actions)
[![Protocol](https://img.shields.io/badge/protocol-iLang_v5.0-1e3a8a?style=for-the-badge&labelColor=0b0f1a)](https://ilang.ai)
[![License](https://img.shields.io/badge/license-MIT-d4a858?style=for-the-badge&labelColor=0b0f1a)](../LICENSE)
[![X](https://img.shields.io/badge/X-@ilanginc-0b0f1a?style=for-the-badge&logo=x&logoColor=d4a858)](https://x.com/ilanginc)

[![Report DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882863.svg)](https://doi.org/10.5281/zenodo.24882863)
[![Dataset DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882865.svg)](https://doi.org/10.5281/zenodo.24882865)
[![Software DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24882867.svg)](https://doi.org/10.5281/zenodo.24882867)

**[humanizer.solutions](https://humanizer.solutions/)** · **[ilang-ai.github.io/humanizer](https://ilang-ai.github.io/humanizer/)** · **[Dataset (JSON)](../datasets/multilingual-llm-lexical-fingerprints-v1.0.json)** · **[Technical Report (PDF)](../paper/computational-stylometry-technical-report-v1.0.pdf)**

[English](../README.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md) | **हिन्दी**

</div>

---

> बाज़ार के ब्लैक-बॉक्स पैराफ़्रेज़र टूल पर्यायवाची शब्दों की अंधाधुंध अदला-बदली में 24.8% तकनीकी शब्दों और आँकड़ों को बिगाड़ देते हैं, जबकि गैर-मूल अंग्रेज़ी शोधकर्ताओं और सटीक तकनीकी दस्तावेज़ों को 26.4% तक गलत एआई फ़्लैग झेलने पड़ते हैं। iLang Humanizer 168 प्रमाणित भाषाई संकेतों का ओपन डेटासेट, बिना किसी बाहरी पैकेज वाला Python CLI ऑडिटर, लाइव ब्राउज़र लैब (humanizer.solutions) और शून्य तथ्य विचलन वाले iLang v5.0 प्रोटोकॉल मॉड्यूल प्रदान करता है।

---

## चार प्रमुख वैज्ञानिक और इंजीनियरिंग आधार

- **168 मापे गए बहुभाषी LLM संकेत (EN / ZH / JA / KO)**: कृत्रिम ट्रांज़िशन शब्दों, दोहरे विरोधाभासी वाक्यों और लंबे डैश के 9x से 31x अति-प्रयोग का सटीक डेटा।
- **बर्स्टिनेस गणित (CV = sigma / mu >= 0.45)**: एकसमान लंबाई वाले वाक्यों को छोटे निष्कर्षों और विस्तृत प्रमाण वाक्यों के संतुलन से सुधारना।
- **मानवीय स्वर के लिए स्पष्ट स्थान, नकली स्लैंग नहीं (0.0% तथ्य विचलन)**: फ़िलर हटाकर लेखक के लिए `[💬]` और `[🗣]` चिह्न छोड़ना तथा सभी आँकड़ों को सुरक्षित रखना।
- **श्रोता अनुमान और `PROFILE` कॉर्पस अंशांकन**: पहले पाठक वर्ग का अनुमान लगाना और लेखक के वास्तविक पुराने लेखों से प्रमाणित शैली अपनाना।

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

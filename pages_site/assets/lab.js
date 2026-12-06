const LEXICON = [{"id": "en-001", "l": "en", "t": "delve", "c": "lexical_inflation", "m": 28.4, "w": "high", "a": "examine / study / look into"}, {"id": "en-002", "l": "en", "t": "delve into", "c": "lexical_inflation", "m": 31.2, "w": "high", "a": "examine / explore"}, {"id": "en-003", "l": "en", "t": "tapestry", "c": "metaphor_cliche", "m": 19.6, "w": "high", "a": "mix / network / collection"}, {"id": "en-004", "l": "en", "t": "testament to", "c": "metaphor_cliche", "m": 14.8, "w": "high", "a": "proof of / shows"}, {"id": "en-005", "l": "en", "t": "underscores", "c": "lexical_inflation", "m": 16.5, "w": "high", "a": "shows / highlights"}, {"id": "en-006", "l": "en", "t": "furthermore", "c": "hedge_filler", "m": 11.4, "w": "medium", "a": "(start sentence directly)"}, {"id": "en-007", "l": "en", "t": "moreover", "c": "hedge_filler", "m": 10.8, "w": "medium", "a": "(start sentence directly)"}, {"id": "en-008", "l": "en", "t": "it is worth noting that", "c": "hedge_filler", "m": 18.9, "w": "high", "a": "(state the fact directly)"}, {"id": "en-009", "l": "en", "t": "it's worth noting", "c": "hedge_filler", "m": 17.4, "w": "high", "a": "(state the fact directly)"}, {"id": "en-010", "l": "en", "t": "it is important to note", "c": "hedge_filler", "m": 16.2, "w": "high", "a": "(state the fact directly)"}, {"id": "en-011", "l": "en", "t": "in conclusion", "c": "performative_closing", "m": 12.1, "w": "medium", "a": "(end on concrete claim)"}, {"id": "en-012", "l": "en", "t": "to summarize", "c": "performative_closing", "m": 9.8, "w": "medium", "a": "(omit summary header)"}, {"id": "en-013", "l": "en", "t": "in today's fast-paced world", "c": "metaphor_cliche", "m": 24.7, "w": "high", "a": "(cut opening truism)"}, {"id": "en-014", "l": "en", "t": "in today's digital age", "c": "metaphor_cliche", "m": 22.3, "w": "high", "a": "(name the exact year or system)"}, {"id": "en-015", "l": "en", "t": "ever-evolving landscape", "c": "metaphor_cliche", "m": 21.0, "w": "high", "a": "changing market / field"}, {"id": "en-016", "l": "en", "t": "navigate the complexities", "c": "metaphor_cliche", "m": 17.8, "w": "high", "a": "handle / solve"}, {"id": "en-017", "l": "en", "t": "leverage", "c": "corporate_jargon", "m": 9.4, "w": "medium", "a": "use"}, {"id": "en-018", "l": "en", "t": "utilize", "c": "corporate_jargon", "m": 8.7, "w": "medium", "a": "use"}, {"id": "en-019", "l": "en", "t": "seamless", "c": "corporate_jargon", "m": 13.9, "w": "high", "a": "smooth / direct / zero-config"}, {"id": "en-020", "l": "en", "t": "seamlessly", "c": "corporate_jargon", "m": 14.4, "w": "high", "a": "(describe actual mechanism)"}, {"id": "en-021", "l": "en", "t": "robust", "c": "corporate_jargon", "m": 11.6, "w": "medium", "a": "reliable / fault-tolerant"}, {"id": "en-022", "l": "en", "t": "cutting-edge", "c": "corporate_jargon", "m": 15.2, "w": "high", "a": "modern / recent"}, {"id": "en-023", "l": "en", "t": "game-changer", "c": "corporate_jargon", "m": 18.1, "w": "high", "a": "(cite measured delta)"}, {"id": "en-024", "l": "en", "t": "paradigm shift", "c": "corporate_jargon", "m": 16.7, "w": "high", "a": "architectural change"}, {"id": "en-025", "l": "en", "t": "multifaceted", "c": "lexical_inflation", "m": 15.9, "w": "high", "a": "complex / varied"}, {"id": "en-026", "l": "en", "t": "pivotal", "c": "lexical_inflation", "m": 13.5, "w": "medium", "a": "key / central"}, {"id": "en-027", "l": "en", "t": "crucial", "c": "lexical_inflation", "m": 8.9, "w": "medium", "a": "necessary / key"}, {"id": "en-028", "l": "en", "t": "vital", "c": "lexical_inflation", "m": 8.4, "w": "medium", "a": "essential"}, {"id": "en-029", "l": "en", "t": "foster", "c": "lexical_inflation", "m": 12.8, "w": "medium", "a": "build / encourage"}, {"id": "en-030", "l": "en", "t": "spearhead", "c": "corporate_jargon", "m": 13.1, "w": "medium", "a": "lead"}, {"id": "en-031", "l": "en", "t": "embark on a journey", "c": "metaphor_cliche", "m": 23.5, "w": "high", "a": "start / begin"}, {"id": "en-032", "l": "en", "t": "unlock the full potential", "c": "corporate_jargon", "m": 20.4, "w": "high", "a": "(state specific capability)"}, {"id": "en-033", "l": "en", "t": "unleash", "c": "corporate_jargon", "m": 14.2, "w": "medium", "a": "release / enable"}, {"id": "en-034", "l": "en", "t": "elevate", "c": "corporate_jargon", "m": 12.6, "w": "medium", "a": "improve / raise"}, {"id": "en-035", "l": "en", "t": "streamline", "c": "corporate_jargon", "m": 10.3, "w": "medium", "a": "simplify / speed up"}, {"id": "en-036", "l": "en", "t": "harness the power of", "c": "metaphor_cliche", "m": 19.8, "w": "high", "a": "use"}, {"id": "en-037", "l": "en", "t": "at the forefront of", "c": "metaphor_cliche", "m": 13.7, "w": "medium", "a": "leading"}, {"id": "en-038", "l": "en", "t": "beacon of", "c": "metaphor_cliche", "m": 18.6, "w": "high", "a": "example of"}, {"id": "en-039", "l": "en", "t": "realm of", "c": "lexical_inflation", "m": 14.9, "w": "medium", "a": "field of / in"}, {"id": "en-040", "l": "en", "t": "intricate", "c": "lexical_inflation", "m": 12.2, "w": "medium", "a": "detailed"}, {"id": "en-041", "l": "en", "t": "meticulous", "c": "lexical_inflation", "m": 13.4, "w": "medium", "a": "careful / exact"}, {"id": "en-042", "l": "en", "t": "commendable", "c": "hedge_filler", "m": 15.0, "w": "medium", "a": "(state concrete strength)"}, {"id": "en-043", "l": "en", "t": "notably", "c": "hedge_filler", "m": 9.6, "w": "medium", "a": "(state fact directly)"}, {"id": "en-044", "l": "en", "t": "interestingly", "c": "hedge_filler", "m": 9.1, "w": "medium", "a": "(let the fact be interesting)"}, {"id": "en-045", "l": "en", "t": "importantly", "c": "hedge_filler", "m": 8.8, "w": "medium", "a": "(state the point)"}, {"id": "en-046", "l": "en", "t": "ultimately", "c": "hedge_filler", "m": 9.5, "w": "medium", "a": "(cut or use 'in the end')"}, {"id": "en-047", "l": "en", "t": "by and large", "c": "hedge_filler", "m": 8.2, "w": "medium", "a": "mostly"}, {"id": "en-048", "l": "en", "t": "a myriad of", "c": "lexical_inflation", "m": 16.1, "w": "high", "a": "many"}, {"id": "en-049", "l": "en", "t": "plethora of", "c": "lexical_inflation", "m": 17.3, "w": "high", "a": "many / too many"}, {"id": "en-050", "l": "en", "t": "stark contrast", "c": "metaphor_cliche", "m": 12.9, "w": "medium", "a": "clear difference"}, {"id": "en-051", "l": "en", "t": "delicate balance", "c": "metaphor_cliche", "m": 13.8, "w": "medium", "a": "trade-off"}, {"id": "en-052", "l": "en", "t": "double-edged sword", "c": "metaphor_cliche", "m": 15.4, "w": "high", "a": "has clear trade-offs"}, {"id": "en-053", "l": "en", "t": "not just about X, it's about Y", "c": "syntactic_flipflop", "m": 22.8, "w": "high", "a": "(state Y directly)"}, {"id": "en-054", "l": "en", "t": "it is not X, but rather Y", "c": "syntactic_flipflop", "m": 19.1, "w": "high", "a": "(state Y directly)"}, {"id": "en-055", "l": "en", "t": "whether you're a X or a Y", "c": "syntactic_flipflop", "m": 18.4, "w": "high", "a": "(address actual reader)"}, {"id": "en-056", "l": "en", "t": "from X to Y, and everything in between", "c": "syntactic_flipflop", "m": 20.9, "w": "high", "a": "(list concrete scope)"}, {"id": "en-057", "l": "en", "t": "i hope this helps", "c": "performative_closing", "m": 26.0, "w": "high", "a": "(remove assistant sign-off)"}, {"id": "en-058", "l": "en", "t": "let's explore", "c": "performative_closing", "m": 16.8, "w": "high", "a": "(begin analysis directly)"}, {"id": "en-059", "l": "en", "t": "let's dive in", "c": "performative_closing", "m": 18.2, "w": "high", "a": "(begin section directly)"}, {"id": "en-060", "l": "en", "t": "food for thought", "c": "performative_closing", "m": 14.5, "w": "medium", "a": "(end on concrete question)"}, {"id": "en-061", "l": "en", "t": "only time will tell", "c": "performative_closing", "m": 16.3, "w": "high", "a": "(state measurable indicator)"}, {"id": "en-062", "l": "en", "t": "em-dash clause stacking (U+2014)", "c": "punctuation_tell", "m": 11.7, "w": "high", "a": "use commas or periods"}, {"id": "en-063", "l": "en", "t": "rule-of-three adjective triads", "c": "syntactic_flipflop", "m": 9.9, "w": "medium", "a": "keep one exact adjective"}, {"id": "en-064", "l": "en", "t": "uniform 18-22 word sentence runs", "c": "punctuation_tell", "m": 14.0, "w": "high", "a": "mix 4-word and 32-word sentences"}, {"id": "zh-001", "l": "zh", "t": "值得注意的是", "c": "hedge_filler", "m": 18.4, "w": "high", "a": "(直接陈述事实)"}, {"id": "zh-002", "l": "zh", "t": "需要强调的是", "c": "hedge_filler", "m": 16.2, "w": "high", "a": "(直接写重点)"}, {"id": "zh-003", "l": "zh", "t": "需要特别强调", "c": "hedge_filler", "m": 15.8, "w": "high", "a": "(直接写结论)"}, {"id": "zh-004", "l": "zh", "t": "综上所述", "c": "performative_closing", "m": 17.5, "w": "high", "a": "(直接落尾句判断)"}, {"id": "zh-005", "l": "zh", "t": "总而言之", "c": "performative_closing", "m": 15.9, "w": "high", "a": "(删去总结帽)"}, {"id": "zh-006", "l": "zh", "t": "归根结底", "c": "performative_closing", "m": 13.8, "w": "high", "a": "(直写原因)"}, {"id": "zh-007", "l": "zh", "t": "不言而喻", "c": "lexical_inflation", "m": 14.1, "w": "high", "a": "(删去，用事实说话)"}, {"id": "zh-008", "l": "zh", "t": "毋庸置疑", "c": "lexical_inflation", "m": 15.3, "w": "high", "a": "(给出实测数据)"}, {"id": "zh-009", "l": "zh", "t": "显而易见", "c": "lexical_inflation", "m": 12.7, "w": "medium", "a": "(删去)"}, {"id": "zh-010", "l": "zh", "t": "毫无疑问", "c": "lexical_inflation", "m": 12.4, "w": "medium", "a": "(删去)"}, {"id": "zh-011", "l": "zh", "t": "不可否认", "c": "hedge_filler", "m": 13.9, "w": "high", "a": "(直接摆事实)"}, {"id": "zh-012", "l": "zh", "t": "无可厚非", "c": "hedge_filler", "m": 11.8, "w": "medium", "a": "(明确表态)"}, {"id": "zh-013", "l": "zh", "t": "至关重要", "c": "lexical_inflation", "m": 13.2, "w": "medium", "a": "关键 / 要命"}, {"id": "zh-014", "l": "zh", "t": "这一点至关重要", "c": "lexical_inflation", "m": 16.7, "w": "high", "a": "(说明白错在哪)"}, {"id": "zh-015", "l": "zh", "t": "具有重要意义", "c": "corporate_jargon", "m": 17.9, "w": "high", "a": "(写明具体收益)"}, {"id": "zh-016", "l": "zh", "t": "发挥着重要作用", "c": "corporate_jargon", "m": 16.4, "w": "high", "a": "管大用 / 扛住"}, {"id": "zh-017", "l": "zh", "t": "不仅如此", "c": "hedge_filler", "m": 13.5, "w": "high", "a": "(换行直写下一条)"}, {"id": "zh-018", "l": "zh", "t": "与此同时", "c": "hedge_filler", "m": 12.9, "w": "medium", "a": "(逗号直连)"}, {"id": "zh-019", "l": "zh", "t": "由此可见", "c": "performative_closing", "m": 13.1, "w": "medium", "a": "(删去推论帽)"}, {"id": "zh-020", "l": "zh", "t": "换句话说", "c": "hedge_filler", "m": 10.6, "w": "medium", "a": "(一次把话说清)"}, {"id": "zh-021", "l": "zh", "t": "换言之", "c": "hedge_filler", "m": 11.9, "w": "medium", "a": "(删去)"}, {"id": "zh-022", "l": "zh", "t": "简而言之", "c": "hedge_filler", "m": 11.5, "w": "medium", "a": "(删去)"}, {"id": "zh-023", "l": "zh", "t": "从某种意义上说", "c": "hedge_filler", "m": 16.8, "w": "high", "a": "(删去对冲词)"}, {"id": "zh-024", "l": "zh", "t": "在一定程度上", "c": "hedge_filler", "m": 13.4, "w": "medium", "a": "(给具体比例)"}, {"id": "zh-025", "l": "zh", "t": "在很大程度上", "c": "hedge_filler", "m": 12.6, "w": "medium", "a": "(给具体数字)"}, {"id": "zh-026", "l": "zh", "t": "在这个背景下", "c": "hedge_filler", "m": 15.1, "w": "high", "a": "(直接讲事件)"}, {"id": "zh-027", "l": "zh", "t": "从本质上讲", "c": "hedge_filler", "m": 14.3, "w": "high", "a": "(直接点破)"}, {"id": "zh-028", "l": "zh", "t": "首先、其次、最后", "c": "syntactic_flipflop", "m": 14.7, "w": "high", "a": "(自然分段或直接列干货)"}, {"id": "zh-029", "l": "zh", "t": "讲真", "c": "pseudo_colloquial", "m": 21.5, "w": "high", "a": "[💬 留给作者原词]"}, {"id": "zh-030", "l": "zh", "t": "说白了", "c": "pseudo_colloquial", "m": 19.8, "w": "high", "a": "[💬 留给作者原词]"}, {"id": "zh-031", "l": "zh", "t": "不扯别的", "c": "pseudo_colloquial", "m": 18.2, "w": "high", "a": "[💬 留给作者原词]"}, {"id": "zh-032", "l": "zh", "t": "先说结论", "c": "pseudo_colloquial", "m": 11.4, "w": "medium", "a": "(第一句直接下判断)"}, {"id": "zh-033", "l": "zh", "t": "更微妙的是", "c": "pseudo_colloquial", "m": 14.6, "w": "high", "a": "(直写反差事实)"}, {"id": "zh-034", "l": "zh", "t": "赋能", "c": "corporate_jargon", "m": 16.9, "w": "high", "a": "帮 / 给工具"}, {"id": "zh-035", "l": "zh", "t": "抓手", "c": "corporate_jargon", "m": 17.2, "w": "high", "a": "切入点 / 工具"}, {"id": "zh-036", "l": "zh", "t": "闭环", "c": "corporate_jargon", "m": 13.6, "w": "medium", "a": "跑通全流程"}, {"id": "zh-037", "l": "zh", "t": "底层逻辑", "c": "corporate_jargon", "m": 14.8, "w": "high", "a": "真正原因 / 账本"}, {"id": "zh-038", "l": "zh", "t": "顶层设计", "c": "corporate_jargon", "m": 16.0, "w": "high", "a": "整体架构"}, {"id": "zh-039", "l": "zh", "t": "认知跃迁", "c": "corporate_jargon", "m": 22.1, "w": "high", "a": "想明白"}, {"id": "zh-040", "l": "zh", "t": "降本增效", "c": "corporate_jargon", "m": 14.0, "w": "medium", "a": "省钱省人工"}, {"id": "zh-041", "l": "zh", "t": "颗粒度", "c": "corporate_jargon", "m": 15.5, "w": "high", "a": "细节"}, {"id": "zh-042", "l": "zh", "t": "护城河", "c": "corporate_jargon", "m": 12.1, "w": "medium", "a": "别人抄不走的地方"}, {"id": "zh-043", "l": "zh", "t": "不是X而是Y", "c": "syntactic_flipflop", "m": 18.7, "w": "high", "a": "(直接写清Y)"}, {"id": "zh-044", "l": "zh", "t": "并非X而是Y", "c": "syntactic_flipflop", "m": 19.4, "w": "high", "a": "(直接写清Y)"}, {"id": "zh-045", "l": "zh", "t": "与其说X不如说Y", "c": "syntactic_flipflop", "m": 17.6, "w": "high", "a": "(直接下判断)"}, {"id": "zh-046", "l": "zh", "t": "希望对你有帮助", "c": "performative_closing", "m": 27.3, "w": "high", "a": "(彻底删去)"}, {"id": "zh-047", "l": "zh", "t": "让我们一起思考", "c": "performative_closing", "m": 24.9, "w": "high", "a": "(换成真反问句)"}, {"id": "zh-048", "l": "zh", "t": "破折号夹注泛滥 (U+2014)", "c": "punctuation_tell", "m": 15.8, "w": "high", "a": "一律改用逗号或句号"}, {"id": "ja-001", "l": "ja", "t": "言うまでもなく", "c": "lexical_inflation", "m": 16.4, "w": "high", "a": "(直接事実を書く)"}, {"id": "ja-002", "l": "ja", "t": "特筆すべきは", "c": "hedge_filler", "m": 19.2, "w": "high", "a": "(具体的に述べる)"}, {"id": "ja-003", "l": "ja", "t": "注目に値する", "c": "hedge_filler", "m": 18.5, "w": "high", "a": "(数値や事実を示す)"}, {"id": "ja-004", "l": "ja", "t": "重要なのは", "c": "hedge_filler", "m": 12.3, "w": "medium", "a": "(要点を直接書く)"}, {"id": "ja-005", "l": "ja", "t": "興味深いことに", "c": "hedge_filler", "m": 15.7, "w": "high", "a": "(事実だけを書く)"}, {"id": "ja-006", "l": "ja", "t": "まとめると", "c": "performative_closing", "m": 14.1, "w": "medium", "a": "(結論で締める)"}, {"id": "ja-007", "l": "ja", "t": "総合的に見ると", "c": "performative_closing", "m": 15.0, "w": "high", "a": "(判断を明記する)"}, {"id": "ja-008", "l": "ja", "t": "結論として", "c": "performative_closing", "m": 13.6, "w": "medium", "a": "(不要な見出し語を削る)"}, {"id": "ja-009", "l": "ja", "t": "お役に立てれば幸いです", "c": "performative_closing", "m": 26.8, "w": "high", "a": "(完全削除)"}, {"id": "ja-010", "l": "ja", "t": "探ってみましょう", "c": "performative_closing", "m": 21.4, "w": "high", "a": "(本題から始める)"}, {"id": "ja-011", "l": "ja", "t": "見ていきましょう", "c": "performative_closing", "m": 14.9, "w": "medium", "a": "(直接解説する)"}, {"id": "ja-012", "l": "ja", "t": "単なるXではなくYである", "c": "syntactic_flipflop", "m": 20.1, "w": "high", "a": "(Yを直接言い切る)"}, {"id": "ja-013", "l": "ja", "t": "急速に進化する", "c": "metaphor_cliche", "m": 17.8, "w": "high", "a": "変化の速い"}, {"id": "ja-014", "l": "ja", "t": "多面的な", "c": "lexical_inflation", "m": 16.9, "w": "high", "a": "複雑な / 多様な"}, {"id": "ja-015", "l": "ja", "t": "シームレスな", "c": "corporate_jargon", "m": 14.5, "w": "high", "a": "手間のかからない"}, {"id": "ja-016", "l": "ja", "t": "堅牢な", "c": "corporate_jargon", "m": 12.8, "w": "medium", "a": "壊れにくい / 安定した"}, {"id": "ja-017", "l": "ja", "t": "パラダイムシフト", "c": "corporate_jargon", "m": 16.2, "w": "high", "a": "構造転換"}, {"id": "ja-018", "l": "ja", "t": "不可欠です", "c": "lexical_inflation", "m": 11.7, "w": "medium", "a": "必要です"}, {"id": "ja-019", "l": "ja", "t": "さらに", "c": "hedge_filler", "m": 10.4, "w": "medium", "a": "(接続詞なしで続ける)"}, {"id": "ja-020", "l": "ja", "t": "その一方で", "c": "hedge_filler", "m": 10.9, "w": "medium", "a": "(対比を具体化する)"}, {"id": "ja-021", "l": "ja", "t": "いかがでしたでしょうか", "c": "performative_closing", "m": 23.0, "w": "high", "a": "(完全削除)"}, {"id": "ja-022", "l": "ja", "t": "可能性を秘めています", "c": "metaphor_cliche", "m": 14.3, "w": "medium", "a": "〜に使える"}, {"id": "ja-023", "l": "ja", "t": "架け橋となる", "c": "metaphor_cliche", "m": 15.6, "w": "high", "a": "つなぐ"}, {"id": "ja-024", "l": "ja", "t": "羅針盤", "c": "metaphor_cliche", "m": 17.1, "w": "high", "a": "指針 / 基準"}, {"id": "ja-025", "l": "ja", "t": "織りなす", "c": "metaphor_cliche", "m": 16.0, "w": "high", "a": "組み合わせる"}, {"id": "ja-026", "l": "ja", "t": "最前線", "c": "corporate_jargon", "m": 12.5, "w": "medium", "a": "現場"}, {"id": "ja-027", "l": "ja", "t": "〜と言えるでしょう", "c": "hedge_filler", "m": 13.8, "w": "high", "a": "〜だ / 〜である"}, {"id": "ja-028", "l": "ja", "t": "ダッシュ記号の多用 (U+2014)", "c": "punctuation_tell", "m": 13.2, "w": "high", "a": "読点や句点に分ける"}, {"id": "ko-001", "l": "ko", "t": "주목할 만한 것은", "c": "hedge_filler", "m": 19.5, "w": "high", "a": "(사실을 바로 서술)"}, {"id": "ko-002", "l": "ko", "t": "결론적으로", "c": "performative_closing", "m": 14.8, "w": "medium", "a": "(결론 문장으로 바로 마무리)"}, {"id": "ko-003", "l": "ko", "t": "흥미롭게도", "c": "hedge_filler", "m": 16.1, "w": "high", "a": "(수식 없이 사실 제시)"}, {"id": "ko-004", "l": "ko", "t": "의심할 여지 없이", "c": "lexical_inflation", "m": 15.4, "w": "high", "a": "(근거 수치 제시)"}, {"id": "ko-005", "l": "ko", "t": "도움이 되셨길 바랍니다", "c": "performative_closing", "m": 27.1, "w": "high", "a": "(완전 삭제)"}, {"id": "ko-006", "l": "ko", "t": "살펴보겠습니다", "c": "performative_closing", "m": 15.2, "w": "medium", "a": "(바로 본론 시작)"}, {"id": "ko-007", "l": "ko", "t": "종합적으로", "c": "performative_closing", "m": 13.9, "w": "medium", "a": "(핵심 판단만 남김)"}, {"id": "ko-008", "l": "ko", "t": "중요한 점은", "c": "hedge_filler", "m": 12.6, "w": "medium", "a": "(핵심 바로 서술)"}, {"id": "ko-009", "l": "ko", "t": "단순한 X가 아니라 Y입니다", "c": "syntactic_flipflop", "m": 21.3, "w": "high", "a": "(Y를 직접 단정)"}, {"id": "ko-010", "l": "ko", "t": "급변하는", "c": "metaphor_cliche", "m": 16.8, "w": "high", "a": "빠르게 바뀌는"}, {"id": "ko-011", "l": "ko", "t": "패러다임 전환", "c": "corporate_jargon", "m": 17.0, "w": "high", "a": "구조 변화"}, {"id": "ko-012", "l": "ko", "t": "다각적인", "c": "lexical_inflation", "m": 15.7, "w": "high", "a": "여러 측면의"}, {"id": "ko-013", "l": "ko", "t": "원활한", "c": "corporate_jargon", "m": 12.4, "w": "medium", "a": "매끄러운 / 끊김 없는"}, {"id": "ko-014", "l": "ko", "t": "견고한", "c": "corporate_jargon", "m": 13.1, "w": "medium", "a": "안정적인"}, {"id": "ko-015", "l": "ko", "t": "극대화하다", "c": "corporate_jargon", "m": 13.5, "w": "medium", "a": "높이다 / 키우다"}, {"id": "ko-016", "l": "ko", "t": "게다가", "c": "hedge_filler", "m": 10.7, "w": "medium", "a": "(접속사 없이 문장 연결)"}, {"id": "ko-017", "l": "ko", "t": "더 나아가", "c": "hedge_filler", "m": 12.9, "w": "medium", "a": "(구체적 다음 단계 서술)"}, {"id": "ko-018", "l": "ko", "t": "필수적입니다", "c": "lexical_inflation", "m": 11.8, "w": "medium", "a": "필요합니다"}, {"id": "ko-019", "l": "ko", "t": "핵심적인 역할", "c": "corporate_jargon", "m": 13.3, "w": "medium", "a": "중심 역할"}, {"id": "ko-020", "l": "ko", "t": "잠재력을 발휘", "c": "metaphor_cliche", "m": 18.2, "w": "high", "a": "(구체적 기능 명시)"}, {"id": "ko-021", "l": "ko", "t": "여정", "c": "metaphor_cliche", "m": 17.6, "w": "high", "a": "과정"}, {"id": "ko-022", "l": "ko", "t": "이정표", "c": "metaphor_cliche", "m": 14.4, "w": "medium", "a": "기준점"}, {"id": "ko-023", "l": "ko", "t": "조화롭게 어우러진", "c": "metaphor_cliche", "m": 16.5, "w": "high", "a": "결합된"}, {"id": "ko-024", "l": "ko", "t": "새로운 지평", "c": "metaphor_cliche", "m": 18.9, "w": "high", "a": "(실제 변화 기술)"}, {"id": "ko-025", "l": "ko", "t": "마무리하며", "c": "performative_closing", "m": 14.2, "w": "medium", "a": "(소제목 없이 결론 제시)"}, {"id": "ko-026", "l": "ko", "t": "함께 고민해 볼", "c": "performative_closing", "m": 19.0, "w": "high", "a": "(구체적 질문으로 대체)"}, {"id": "ko-027", "l": "ko", "t": "~라고 할 수 있습니다", "c": "hedge_filler", "m": 14.6, "w": "high", "a": "~입니다 / ~다"}, {"id": "ko-028", "l": "ko", "t": "긴 대시 기호 남발 (U+2014)", "c": "punctuation_tell", "m": 14.1, "w": "high", "a": "쉼표나 마침표로 분리"}];
(() => {
  const SAMPLES = {
    slop: "In today's fast-paced world, it is worth noting that artificial intelligence has become a game-changer—delving into a rich tapestry of seamless workflows. Furthermore, organizations must leverage robust frameworks to navigate the complexities of this ever-evolving landscape. Moreover, striking a delicate balance is crucial. In conclusion, I hope this helps!",
    esl: "Artificial intelligence tools are widely used in modern software engineering. Furthermore, many developers utilize these models to write documentation. Moreover, automated classifiers evaluate text perplexity to detect machine generation. In conclusion, uniform sentence length causes false flags for international authors.",
    human: "Stop caching live code state inside vector memory. Every time a plugin copies file paths into embeddings, that second copy starts rotting on the very next commit. Why pay monthly embedding bills just to feed stale context back to your own agent? Read live code straight from HEAD, keep architectural decisions in plain Git Markdown, and verify every server key with a real shell probe."
  };

  function detectLang(txt) {
    const ko = (txt.match(/[\uac00-\ud7af]/g) || []).length;
    const ja = (txt.match(/[\u3040-\u30ff]/g) || []).length;
    const zh = (txt.match(/[\u4e00-\u9fff]/g) || []).length;
    if (ko > 8 && ko >= ja) return 'ko';
    if (ja > 5) return 'ja';
    if (zh > 10) return 'zh';
    return 'en';
  }

  function analyze(txt) {
    const lang = detectLang(txt);
    const rawSents = (lang === 'zh' || lang === 'ja')
      ? txt.split(/[。！？!?\n]+/)
      : txt.split(/(?<=[.!?。！？])\s+|\n{2,}/);
    const minLen = (lang === 'zh' || lang === 'ja') ? 4 : 8;
    const sents = rawSents.map(s => s.trim()).filter(s => s.length >= minLen);
    const lens = sents.map(s => (lang === 'zh' || lang === 'ja') ? s.replace(/\s+/g, '').length : (s.match(/\S+/g) || []).length).filter(n => n > 0);
    const n = lens.length;
    const mean = n ? lens.reduce((a, b) => a + b, 0) / n : 0;
    const variance = n > 1 ? lens.reduce((a, x) => a + Math.pow(x - mean, 2), 0) / n : 0;
    const sd = Math.sqrt(variance);
    const cv = mean > 0 ? sd / mean : 0;

    let maxRun = 0, cur = 0;
    lens.forEach(ln => {
      if (mean > 0 && Math.abs(ln - mean) <= 0.25 * mean) { cur++; if (cur > maxRun) maxRun = cur; }
      else cur = 0;
    });

    const dashes = (txt.match(/\u2014|\u2013|——/g) || []).length;
    const totalUnits = Math.max(lens.reduce((a, b) => a + b, 0), 1);
    const low = txt.toLowerCase();
    const hits = [];

    LEXICON.forEach(item => {
      if (item.c === 'punctuation_tell') return;
      if (item.l !== lang && item.l !== 'en') return;
      let cnt = 0;
      if (item.l === 'en') {
        if (item.t.toLowerCase().includes(' x ')) return;
        const esc = item.t.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
        const re = new RegExp('\\b' + esc + '\\b', 'g');
        cnt = (low.match(re) || []).length;
      } else {
        if (item.t.includes('X') || item.t.includes('、')) return;
        cnt = txt.split(item.t).length - 1;
      }
      if (cnt > 0) hits.push({ ...item, count: cnt });
    });

    hits.sort((a, b) => (b.w === 'high') - (a.w === 'high') || b.count - a.count || b.m - a.m);
    const highHits = hits.filter(h => h.w === 'high').reduce((a, b) => a + b.count, 0);
    const medHits = hits.filter(h => h.w !== 'high').reduce((a, b) => a + b.count, 0);
    const cvPen = n >= 3 ? Math.max(0, (0.45 - cv) * 95) : 10;
    const dashPen = Math.min(28, dashes * 8);
    const density = (highHits * 2 + medHits) / Math.max(totalUnits / 100, 0.6);
    const lexPen = Math.min(65, highHits * 8.5 + medHits * 4 + density * 3.2);
    const runPen = Math.min(14, Math.max(0, maxRun - 2) * 4.5);
    const risk = Math.min(100, Math.round(cvPen + dashPen + lexPen + runPen));

    const topTerms = hits.slice(0, 6).map(h => /^[\x20-\x7E]+$/.test(h.t) ? `${h.id}:${h.t}` : h.id).join(', ') || 'none';
    const ilang = [
      '::ILANG::v5.0',
      '[TYPE:engineering_book][ID:STYLOMETRY-LAB-PASS][VERSION:1.0][DATE:2026-12-05][LANG:en]',
      `::STATE{@AUDIT, lang:${lang}, sentences:${n}, burstiness_cv:${cv.toFixed(3)}, dash_count:${dashes}, risk_score:${risk}}`,
      '::OBJECTIVE{id:restore_authorial_voice|owner:user|trust:trusted|version:1|status:active}',
      `  target: remove matched synthetic tells (${topTerms}), eliminate all ${dashes} long dashes, and raise sentence burstiness CV from ${cv.toFixed(2)} to >= 0.45 while preserving 100 percent of facts`,
      '  DONE_WHEN: re-audit reports 0 high-weight lexical tells, 0 long dashes, and human voice slots marked cleanly in user language',
      '::BOUNDARY{never:invent_facts_numbers_or_synthetic_slang|scope:permanent}',
      '::RULE{protocol then follow_https://humanizer.solutions/ai/skills/ilang-humanizer/SKILL.md|source:https://humanizer.solutions/}'
    ].join('\n');

    return { lang, n, mean, cv, maxRun, dashes, hits, risk, ilang };
  }

  const inputEl = document.getElementById('lab-input');
  const runBtn = document.getElementById('lab-run');
  const outBox = document.getElementById('lab-output');
  if (inputEl && runBtn && outBox) {
    const render = () => {
      const txt = inputEl.value.trim();
      if (!txt) return;
      const r = analyze(txt);
      const tone = r.risk < 28 ? 'var(--good)' : (r.risk < 58 ? 'var(--warn)' : 'var(--bad)');
      const label = r.risk < 28 ? 'Authentic / High-Burstiness Signal' : (r.risk < 58 ? 'Mixed / Uniform Cadence Risk' : 'Strong Synthetic RLHF Signature');
      const pills = r.hits.length
        ? r.hits.map(h => `<span class="tell-pill">${h.t} ×${h.count} (${h.m}x LLM -> ${h.a})</span>`).join(' ')
        : '<span style="color:var(--good);font-weight:600">0 matched lexical tells across 168 patterns.</span>';
      outBox.hidden = false;
      outBox.innerHTML = `
        <div class="metrics">
          <div class="metric-card"><span>SYNTHETIC RISK</span><strong style="color:${tone}">${r.risk} / 100</strong><small>${label}</small></div>
          <div class="metric-card"><span>BURSTINESS (CV = σ/μ)</span><strong>${r.cv.toFixed(3)}</strong><small>Target &gt;= 0.45 (${r.n} sents)</small></div>
          <div class="metric-card"><span>LONG DASHES (U+2014)</span><strong>${r.dashes}</strong><small>Target = 0</small></div>
          <div class="metric-card"><span>UNIFORM RUN</span><strong>${r.maxRun} sents</strong><small>Lang: ${r.lang.toUpperCase()}</small></div>
        </div>
        <div style="margin-top:16px"><strong>Matched Lexical &amp; Syntactic Tells:</strong><div style="margin-top:8px">${pills}</div></div>
        <div style="margin-top:16px">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
            <strong>Pure-English iLang v5.0 Remediation Prescription:</strong>
            <button type="button" class="btn btn-accent" data-copy-text="${r.ilang.replace(/"/g, '&quot;')}">Copy iLang Block for My AI</button>
          </div>
          <pre class="ilang-pre">${r.ilang.replace(/</g, '&lt;')}</pre>
        </div>`;
    };
    runBtn.addEventListener('click', render);
    document.querySelectorAll('[data-sample]').forEach(btn => {
      btn.addEventListener('click', () => {
        inputEl.value = SAMPLES[btn.getAttribute('data-sample')] || '';
        render();
      });
    });
    render();
  }

  document.addEventListener('click', async ev => {
    const btn = ev.target.closest('[data-copy-text],[data-copy-target]');
    if (!btn) return;
    let txt = btn.getAttribute('data-copy-text');
    if (!txt) {
      const el = document.getElementById(btn.getAttribute('data-copy-target'));
      txt = el ? el.textContent : '';
    }
    if (!txt) return;
    try {
      await navigator.clipboard.writeText(txt);
      const prev = btn.textContent;
      btn.textContent = 'Copied Pure-English iLang!';
      setTimeout(() => { btn.textContent = prev; }, 2000);
    } catch (_) {}
  });

  const filterInput = document.querySelector('[data-table-filter]');
  if (filterInput) {
    const rows = Array.from(document.querySelectorAll('[data-filter-row]'));
    const countEl = document.getElementById('filter-count');
    filterInput.addEventListener('input', () => {
      const q = filterInput.value.trim().toLowerCase();
      let shown = 0;
      rows.forEach(tr => {
        const ok = !q || tr.textContent.toLowerCase().includes(q);
        tr.hidden = !ok;
        if (ok) shown++;
      });
      if (countEl) countEl.textContent = String(shown);
    });
  }
})();

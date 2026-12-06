"""مولّد تلقائياً — مكتبة snownlp لـ APL.

مكتبة snownlp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snownlp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNOWNLP_FUNCS = {
    "سنونلب_تاج_تاج": "snownlp.tag.tag",
    "سنونلب_تاج_تاج_كل": "snownlp.tag.tag_all",
    "سنونلب_تاج_ترين": "snownlp.tag.train",
    "سنونلب_تاج_حمّل": "snownlp.tag.load",
    "سنونلب_تاج_ساف": "snownlp.tag.save",
    "سنونلب_سنو_NLP": "snownlp.SnowNLP",
    "سنونلب_سنو_NLP_سوماري": "snownlp.SnowNLP.summary",
    "سنونلب_سنو_NLP_سيم": "snownlp.SnowNLP.sim",
    "سنونلب_سنو_NLP_كيوردس": "snownlp.SnowNLP.keywords",
    "سنونلب_سوماري_تيكسترانك_كيورد_نص_رانك": "snownlp.summary.textrank.KeywordTextRank",
    "سنونلب_سوماري_تيكسترانك_كيورد_نص_رانك_توب": "snownlp.summary.textrank.KeywordTextRank.top",
    "سنونلب_سوماري_تيكسترانك_كيورد_نص_رانك_توب_فهرس": "snownlp.summary.textrank.KeywordTextRank.top_index",
    "سنونلب_سوماري_تيكسترانك_كيورد_نص_رانك_سولف": "snownlp.summary.textrank.KeywordTextRank.solve",
    "سنونلب_سوماري_تيكسترانك_نص_رانك": "snownlp.summary.textrank.TextRank",
    "سنونلب_سوماري_تيكسترانك_نص_رانك_توب": "snownlp.summary.textrank.TextRank.top",
    "سنونلب_سوماري_تيكسترانك_نص_رانك_توب_فهرس": "snownlp.summary.textrank.TextRank.top_index",
    "سنونلب_سوماري_تيكسترانك_نص_رانك_سولف": "snownlp.summary.textrank.TextRank.solve",
    "سنونلب_سوماري_كلمات_ميرج_سيمبل_ميرج": "snownlp.summary.words_merge.SimpleMerge",
    "سنونلب_سوماري_كلمات_ميرج_سيمبل_ميرج_ميرج": "snownlp.summary.words_merge.SimpleMerge.merge",
    "سنونلب_سيج_ترين": "snownlp.seg.train",
    "سنونلب_سيج_حمّل": "snownlp.seg.load",
    "سنونلب_سيج_ساف": "snownlp.seg.save",
    "سنونلب_سيج_سيج": "snownlp.seg.seg",
    "سنونلب_سيج_سينجل_سيج": "snownlp.seg.single_seg",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_تاج": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.tag",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_ترين": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.train",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_حمّل": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.load",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_ديف": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.div",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_ساف": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.save",
    "سنونلب_سيج_ي_09_2047_تشاراكتير_باسيد_جينيراتيف_موديل_سجل_بروب": "snownlp.seg.y09_2047.CharacterBasedGenerativeModel.log_prob",
    "سنونلب_سيم_بم_25_BM25": "snownlp.sim.bm25.BM25",
    "سنونلب_سيم_بم_25_BM25_سيم": "snownlp.sim.bm25.BM25.sim",
    "سنونلب_سيم_بم_25_BM25_سيمال": "snownlp.sim.bm25.BM25.simall",
    "سنونلب_سيم_بم_25_BM25_ينيت": "snownlp.sim.bm25.BM25.init",
    "سنونلب_سينتيمينت_ترين": "snownlp.sentiment.train",
    "سنونلب_سينتيمينت_حمّل": "snownlp.sentiment.load",
    "سنونلب_سينتيمينت_ساف": "snownlp.sentiment.save",
    "سنونلب_سينتيمينت_سينتيمينت": "snownlp.sentiment.Sentiment",
    "سنونلب_سينتيمينت_سينتيمينت_ترين": "snownlp.sentiment.Sentiment.train",
    "سنونلب_سينتيمينت_سينتيمينت_حمّل": "snownlp.sentiment.Sentiment.load",
    "سنونلب_سينتيمينت_سينتيمينت_ساف": "snownlp.sentiment.Sentiment.save",
    "سنونلب_سينتيمينت_سينتيمينت_كلاسيفي": "snownlp.sentiment.Sentiment.classify",
    "سنونلب_سينتيمينت_سينتيمينت_هاندل": "snownlp.sentiment.Sentiment.handle",
    "سنونلب_سينتيمينت_كلاسيفي": "snownlp.sentiment.classify",
    "سنونلب_كلاسيفيكاتيون_بيس_بيس": "snownlp.classification.bayes.Bayes",
    "سنونلب_كلاسيفيكاتيون_بيس_بيس_ترين": "snownlp.classification.bayes.Bayes.train",
    "سنونلب_كلاسيفيكاتيون_بيس_بيس_حمّل": "snownlp.classification.bayes.Bayes.load",
    "سنونلب_كلاسيفيكاتيون_بيس_بيس_ساف": "snownlp.classification.bayes.Bayes.save",
    "سنونلب_كلاسيفيكاتيون_بيس_بيس_كلاسيفي": "snownlp.classification.bayes.Bayes.classify",
    "سنونلب_نورمال_بينين_بين_ين": "snownlp.normal.pinyin.PinYin",
    "سنونلب_نورمال_بينين_بين_ين_جلب": "snownlp.normal.pinyin.PinYin.get",
    "سنونلب_نورمال_جلب_بينين": "snownlp.normal.get_pinyin",
    "سنونلب_نورمال_جلب_سينتينسيس": "snownlp.normal.get_sentences",
    "سنونلب_نورمال_زه_2_هانس": "snownlp.normal.zh2hans",
    "سنونلب_نورمال_زه_ترانسفير": "snownlp.normal.zh.transfer",
    "سنونلب_نورمال_صفّي_إيقاف": "snownlp.normal.filter_stop",
    "سنونلب_وتيلس_تري_تري": "snownlp.utils.trie.Trie",
    "سنونلب_وتيلس_تري_تري_أدرج": "snownlp.utils.trie.Trie.insert",
    "سنونلب_وتيلس_تري_تري_ترانسلات": "snownlp.utils.trie.Trie.translate",
    "سنونلب_وتيلس_تري_تري_جد": "snownlp.utils.trie.Trie.find",
    "سنونلب_وتيلس_تنت_تن_T": "snownlp.utils.tnt.TnT",
    "سنونلب_وتيلس_تنت_تن_T_تاج": "snownlp.utils.tnt.TnT.tag",
    "سنونلب_وتيلس_تنت_تن_T_ترين": "snownlp.utils.tnt.TnT.train",
    "سنونلب_وتيلس_تنت_تن_T_تنت_ديف": "snownlp.utils.tnt.TnT.tnt_div",
    "سنونلب_وتيلس_تنت_تن_T_جيتيوس": "snownlp.utils.tnt.TnT.geteos",
    "سنونلب_وتيلس_تنت_تن_T_حمّل": "snownlp.utils.tnt.TnT.load",
    "سنونلب_وتيلس_تنت_تن_T_ساف": "snownlp.utils.tnt.TnT.save",
    "سنونلب_وتيلس_جود_تورينج_جيتز": "snownlp.utils.good_turing.getz",
    "سنونلب_وتيلس_جود_تورينج_ليست_سكوار": "snownlp.utils.good_turing.least_square",
    "سنونلب_وتيلس_جود_تورينج_مين": "snownlp.utils.good_turing.main",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب": "snownlp.utils.frequency.BaseProb",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب_جلب": "snownlp.utils.frequency.BaseProb.get",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب_جيتسوم": "snownlp.utils.frequency.BaseProb.getsum",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب_سامبليس": "snownlp.utils.frequency.BaseProb.samples",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب_فريق": "snownlp.utils.frequency.BaseProb.freq",
    "سنونلب_وتيلس_فريكوينسي_أساس_بروب_يكسيستس": "snownlp.utils.frequency.BaseProb.exists",
    "سنونلب_وتيلس_فريكوينسي_أضف_واحد_بروب": "snownlp.utils.frequency.AddOneProb",
    "سنونلب_وتيلس_فريكوينسي_أضف_واحد_بروب_أضف": "snownlp.utils.frequency.AddOneProb.add",
    "سنونلب_وتيلس_فريكوينسي_جود_تورينج_بروب": "snownlp.utils.frequency.GoodTuringProb",
    "سنونلب_وتيلس_فريكوينسي_جود_تورينج_بروب_أضف": "snownlp.utils.frequency.GoodTuringProb.add",
    "سنونلب_وتيلس_فريكوينسي_جود_تورينج_بروب_جلب": "snownlp.utils.frequency.GoodTuringProb.get",
    "سنونلب_وتيلس_فريكوينسي_نورمال_بروب": "snownlp.utils.frequency.NormalProb",
    "سنونلب_وتيلس_فريكوينسي_نورمال_بروب_أضف": "snownlp.utils.frequency.NormalProb.add",
}

SNOWNLP_CONSTS = {
}

IMPORT_MODULES = ['snownlp', 'snownlp.classification.bayes', 'snownlp.normal', 'snownlp.normal.pinyin', 'snownlp.normal.zh', 'snownlp.seg', 'snownlp.seg.seg', 'snownlp.seg.y09_2047', 'snownlp.sentiment', 'snownlp.sim.bm25', 'snownlp.summary.textrank', 'snownlp.summary.words_merge', 'snownlp.tag', 'snownlp.utils.frequency', 'snownlp.utils.good_turing', 'snownlp.utils.tnt', 'snownlp.utils.trie']
IMPORT_CHECK = r"(?<![\w.])(?:snownlp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNOWNLP_HELP = [
    "# snownlp - مكتبة snownlp للغة APL",
]

_SNOWNLP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snownlp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNOWNLP_CONSTS:
        return SNOWNLP_CONSTS[word]
    if word in SNOWNLP_FUNCS:
        return SNOWNLP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNOWNLP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNOWNLP_TOKEN.sub(_snownlp_replace, text)

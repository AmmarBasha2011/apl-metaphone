"""مولّد تلقائياً — مكتبة metaphone لـ APL.

مكتبة metaphone للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metaphone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METAPHONE_FUNCS = {
    "ميتافون_كلمة_كلمة": "metaphone.word.Word",
    "ميتافون_كلمة_كلمة_جلب_ليتيرس": "metaphone.word.Word.get_letters",
    "ميتافون_ميتافون_داوبل_ميتافون": "metaphone.metaphone.DoubleMetaphone",
    "ميتافون_ميتافون_داوبل_ميتافون_بارس": "metaphone.metaphone.DoubleMetaphone.parse",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ب": "metaphone.metaphone.DoubleMetaphone.process_b",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ب_2": "metaphone.metaphone.DoubleMetaphone.process_p",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ت": "metaphone.metaphone.DoubleMetaphone.process_t",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ج": "metaphone.metaphone.DoubleMetaphone.process_g",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ج_2": "metaphone.metaphone.DoubleMetaphone.process_j",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_د": "metaphone.metaphone.DoubleMetaphone.process_d",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ر": "metaphone.metaphone.DoubleMetaphone.process_r",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ز": "metaphone.metaphone.DoubleMetaphone.process_z",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_س": "metaphone.metaphone.DoubleMetaphone.process_s",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ف": "metaphone.metaphone.DoubleMetaphone.process_f",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ف_2": "metaphone.metaphone.DoubleMetaphone.process_v",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ق": "metaphone.metaphone.DoubleMetaphone.process_q",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ك": "metaphone.metaphone.DoubleMetaphone.process_c",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ك_2": "metaphone.metaphone.DoubleMetaphone.process_k",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_كس": "metaphone.metaphone.DoubleMetaphone.process_x",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ل": "metaphone.metaphone.DoubleMetaphone.process_l",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_م": "metaphone.metaphone.DoubleMetaphone.process_m",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ن": "metaphone.metaphone.DoubleMetaphone.process_n",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ه": "metaphone.metaphone.DoubleMetaphone.process_h",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_و": "metaphone.metaphone.DoubleMetaphone.process_w",
    "ميتافون_ميتافون_داوبل_ميتافون_بروسيس_ينيتيال_فويلس": "metaphone.metaphone.DoubleMetaphone.process_initial_vowels",
    "ميتافون_ميتافون_داوبل_ميتافون_تشيك_كلمة_بدء": "metaphone.metaphone.DoubleMetaphone.check_word_start",
    "ميتافون_ميتافون_داوبليميتافون": "metaphone.metaphone.doublemetaphone",
}

METAPHONE_CONSTS = {
}

IMPORT_MODULES = ['metaphone', 'metaphone.metaphone', 'metaphone.word']
IMPORT_CHECK = r"(?<![\w.])(?:metaphone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METAPHONE_HELP = [
    "# metaphone - مكتبة metaphone للغة APL",
]

_METAPHONE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _metaphone_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METAPHONE_CONSTS:
        return METAPHONE_CONSTS[word]
    if word in METAPHONE_FUNCS:
        return METAPHONE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METAPHONE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METAPHONE_TOKEN.sub(_metaphone_replace, text)

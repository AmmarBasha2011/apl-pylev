"""مولّد تلقائياً — مكتبة pylev لـ APL.

مكتبة pylev للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylev، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLEV_FUNCS = {
    "بيليف_داميراو_داميراو_ليفينشتين": "pylev.damerau.damerau_levenshtein",
    "بيليف_ريكورسيف_ريكورسيف_ليفينشتين": "pylev.recursive.recursive_levenshtein",
    "بيليف_كلاسيك_كلاسيك_ليفينشتين": "pylev.classic.classic_levenshtein",
    "بيليف_وف_وف_ليفينشتين": "pylev.wf.wf_levenshtein",
    "بيليف_وف_وفي_ليفينشتين": "pylev.wf.wfi_levenshtein",
}

PYLEV_CONSTS = {
    "بيليف_داميراو_PY2": "pylev.damerau.PY2",
    "بيليف_وف_PY2": "pylev.wf.PY2",
}

IMPORT_MODULES = ['pylev', 'pylev.classic', 'pylev.damerau', 'pylev.recursive', 'pylev.wf']
IMPORT_CHECK = r"(?<![\w.])(?:pylev)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLEV_HELP = [
    "# pylev - مكتبة pylev للغة APL",
]

_PYLEV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylev_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLEV_CONSTS:
        return PYLEV_CONSTS[word]
    if word in PYLEV_FUNCS:
        return PYLEV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLEV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLEV_TOKEN.sub(_pylev_replace, text)

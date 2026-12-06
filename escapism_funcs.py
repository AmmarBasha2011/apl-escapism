"""مولّد تلقائياً — مكتبة escapism لـ APL.

مكتبة escapism للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية escapism، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESCAPISM_FUNCS = {
    "يسكابيسم_ساف_سلوج": "escapism.safe_slug",
    "يسكابيسم_مولتي_سلوج": "escapism.multi_slug",
    "يسكابيسم_هل_فاليد_افتراضي": "escapism.is_valid_default",
    "يسكابيسم_هل_فاليد_لابيل": "escapism.is_valid_label",
    "يسكابيسم_هل_فاليد_وبجيكت_اسم": "escapism.is_valid_object_name",
    "يسكابيسم_ونيسكاب": "escapism.unescape",
    "يسكابيسم_يسكاب": "escapism.escape",
}

ESCAPISM_CONSTS = {
    "يسكابيسم_يسكاب_CHAR": "escapism.ESCAPE_CHAR",
}

IMPORT_MODULES = ['escapism']
IMPORT_CHECK = r"(?<![\w.])(?:escapism)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESCAPISM_HELP = [
    "# escapism - مكتبة escapism للغة APL",
]

_ESCAPISM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _escapism_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESCAPISM_CONSTS:
        return ESCAPISM_CONSTS[word]
    if word in ESCAPISM_FUNCS:
        return ESCAPISM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESCAPISM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESCAPISM_TOKEN.sub(_escapism_replace, text)

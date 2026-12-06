"""مولّد تلقائياً — مكتبة json_fix لـ APL.

مكتبة json_fix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_fix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_FIX_FUNCS = {
    "جسون_فيكس_باتشيد_جسون_ينكودير": "json_fix.PatchedJsonEncoder",
    "جسون_فيكس_باتشيد_جسون_ينكودير_افتراضي": "json_fix.PatchedJsonEncoder.default",
    "جسون_فيكس_باتشيد_جسون_ينكودير_ينكود": "json_fix.PatchedJsonEncoder.encode",
    "جسون_فيكس_فيكس_يت": "json_fix.fix_it",
    "جسون_فيكس_هاندل_ريكورسيون": "json_fix.handle_recursion",
    "جسون_فيكس_وبجيكت_إلى_جسونابل": "json_fix.object_to_jsonable",
}

JSON_FIX_CONSTS = {
}

IMPORT_MODULES = ['json_fix']
IMPORT_CHECK = r"(?<![\w.])(?:json_fix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_FIX_HELP = [
    "# json_fix - مكتبة json_fix للغة APL",
]

_JSON_FIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_fix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_FIX_CONSTS:
        return JSON_FIX_CONSTS[word]
    if word in JSON_FIX_FUNCS:
        return JSON_FIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_FIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_FIX_TOKEN.sub(_json_fix_replace, text)

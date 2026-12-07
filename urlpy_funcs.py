"""مولّد تلقائياً — مكتبة urlpy لـ APL.

مكتبة urlpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية urlpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

URLPY_FUNCS = {
    "ورلبي_URL": "urlpy.URL",
    "ورلبي_URL_ابسباث": "urlpy.URL.abspath",
    "ورلبي_URL_احذف_افتراضي_بورت": "urlpy.URL.remove_default_port",
    "ورلبي_URL_انسخ": "urlpy.URL.copy",
    "ورلبي_URL_بارس": "urlpy.URL.parse",
    "ورلبي_URL_بونيكود": "urlpy.URL.punycode",
    "ورلبي_URL_ديبارام": "urlpy.URL.deparam",
    "ورلبي_URL_ديفراج": "urlpy.URL.defrag",
    "ورلبي_URL_ديوسيرينفو": "urlpy.URL.deuserinfo",
    "ورلبي_URL_ريلاتيف": "urlpy.URL.relative",
    "ورلبي_URL_سانيتيز": "urlpy.URL.sanitize",
    "ورلبي_URL_صفّي_بارامس": "urlpy.URL.filter_params",
    "ورلبي_URL_كانونيكال": "urlpy.URL.canonical",
    "ورلبي_URL_ونبونيكود": "urlpy.URL.unpunycode",
    "ورلبي_URL_ونيسكاب": "urlpy.URL.unescape",
    "ورلبي_URL_يسكاب": "urlpy.URL.escape",
    "ورلبي_URL_يكويف": "urlpy.URL.equiv",
    "ورلبي_بارس": "urlpy.parse",
}

URLPY_CONSTS = {
    "ورلبي_URL_PATH": "urlpy.URL.PATH",
    "ورلبي_URL_QUERY": "urlpy.URL.QUERY",
    "ورلبي_URL_فراجمينت": "urlpy.URL.FRAGMENT",
    "ورلبي_URL_وسيرينفو": "urlpy.URL.USERINFO",
}

IMPORT_MODULES = ['urlpy']
IMPORT_CHECK = r"(?<![\w.])(?:urlpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

URLPY_HELP = [
    "# urlpy - مكتبة urlpy للغة APL",
]

_URLPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _urlpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in URLPY_CONSTS:
        return URLPY_CONSTS[word]
    if word in URLPY_FUNCS:
        return URLPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def URLPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _URLPY_TOKEN.sub(_urlpy_replace, text)

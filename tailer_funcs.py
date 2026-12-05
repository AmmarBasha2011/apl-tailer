"""مولّد تلقائياً — مكتبة tailer لـ APL.

مكتبة tailer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tailer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAILER_FUNCS = {
    "تيلير_تيلير": "tailer.Tailer",
    "تيلير_تيلير_أغلق": "tailer.Tailer.close",
    "تيلير_تيلير_ابحث": "tailer.Tailer.seek",
    "تيلير_تيلير_ابحث_سطر": "tailer.Tailer.seek_line",
    "تيلير_تيلير_ابحث_سطر_فوروارد": "tailer.Tailer.seek_line_forward",
    "تيلير_تيلير_ابحث_نهاية": "tailer.Tailer.seek_end",
    "تيلير_تيلير_اقرأ": "tailer.Tailer.read",
    "تيلير_تيلير_ذيل": "tailer.Tailer.tail",
    "تيلير_تيلير_رأس": "tailer.Tailer.head",
    "تيلير_تيلير_سبليتلينيس": "tailer.Tailer.splitlines",
    "تيلير_تيلير_فولو": "tailer.Tailer.follow",
    "تيلير_ذيل": "tailer.tail",
    "تيلير_رأس": "tailer.head",
    "تيلير_فولو": "tailer.follow",
    "تيلير_مين": "tailer.main",
}

TAILER_CONSTS = {
}

IMPORT_MODULES = ['tailer']
IMPORT_CHECK = r"(?<![\w.])(?:tailer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAILER_HELP = [
    "# tailer - مكتبة tailer للغة APL",
]

_TAILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tailer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAILER_CONSTS:
        return TAILER_CONSTS[word]
    if word in TAILER_FUNCS:
        return TAILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAILER_TOKEN.sub(_tailer_replace, text)

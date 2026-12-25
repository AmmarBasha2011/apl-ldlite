"""مولّد تلقائياً — مكتبة ldlite لـ APL.

مكتبة ldlite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ldlite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LDLITE_FUNCS = {
    "مكتبة_LD_ليت": "ldlite.LDLite",
    "مكتبة_LD_ليت_أسقط_تابليس": "ldlite.LDLite.drop_tables",
    "مكتبة_LD_ليت_إلى_كسف": "ldlite.LDLite.to_csv",
    "مكتبة_LD_ليت_إلى_كسلسكس": "ldlite.LDLite.to_xlsx",
    "مكتبة_LD_ليت_سيليكت": "ldlite.LDLite.select",
    "مكتبة_LD_ليت_ضبط_وكابي_أقصى_ريتريس": "ldlite.LDLite.set_okapi_max_retries",
    "مكتبة_LD_ليت_ضبط_وكابي_مهلة": "ldlite.LDLite.set_okapi_timeout",
    "مكتبة_LD_ليت_كونيكت_دب": "ldlite.LDLite.connect_db",
    "مكتبة_LD_ليت_كونيكت_دب_بوستجريسقل": "ldlite.LDLite.connect_db_postgresql",
    "مكتبة_LD_ليت_كونيكت_وكابي": "ldlite.LDLite.connect_okapi",
    "مكتبة_LD_ليت_كويت": "ldlite.LDLite.quiet",
    "مكتبة_LD_ليت_كويري": "ldlite.LDLite.query",
    "مكتبة_LD_ليت_يكسبورت_كسف": "ldlite.LDLite.export_csv",
    "مكتبة_LD_ليت_يكسبورت_يكسيل": "ldlite.LDLite.export_excel",
    "مكتبة_LD_ليت_يكسبيريمينتال_كونيكت_دب_سقليت": "ldlite.LDLite.experimental_connect_db_sqlite",
}

LDLITE_CONSTS = {
}

IMPORT_MODULES = ['ldlite']
IMPORT_CHECK = r"(?<![\w.])(?:ldlite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LDLITE_HELP = [
    "# ldlite - مكتبة ldlite للغة APL",
]

_LDLITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ldlite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LDLITE_CONSTS:
        return LDLITE_CONSTS[word]
    if word in LDLITE_FUNCS:
        return LDLITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LDLITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LDLITE_TOKEN.sub(_ldlite_replace, text)

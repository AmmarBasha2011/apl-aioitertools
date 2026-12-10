"""مولّد تلقائياً — مكتبة aioitertools لـ APL.

مكتبة aioitertools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aioitertools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOITERTOOLS_FUNCS = {
    "يويتيرتولس_اسينسيو_اس_جينيراتيد": "aioitertools.asyncio.as_generated",
    "يويتيرتولس_اسينسيو_اس_كومبليتيد": "aioitertools.asyncio.as_completed",
    "يويتيرتولس_اسينسيو_جاثير": "aioitertools.asyncio.gather",
    "يويتيرتولس_اسينسيو_جاثير_تكرار": "aioitertools.asyncio.gather_iter",
    "يويتيرتولس_بويلتينس_أدنى": "aioitertools.builtins.min",
    "يويتيرتولس_بويلتينس_أقصى": "aioitertools.builtins.max",
    "يويتيرتولس_بويلتينس_أي": "aioitertools.builtins.any",
    "يويتيرتولس_بويلتينس_اضمم": "aioitertools.builtins.zip",
    "يويتيرتولس_بويلتينس_التالي": "aioitertools.builtins.next",
    "يويتيرتولس_بويلتينس_تكرار": "aioitertools.builtins.iter",
    "يويتيرتولس_بويلتينس_سينتينيل": "aioitertools.builtins.Sentinel",
    "يويتيرتولس_بويلتينس_صف": "aioitertools.builtins.tuple",
    "يويتيرتولس_بويلتينس_ضبط": "aioitertools.builtins.set",
    "يويتيرتولس_بويلتينس_طبّق": "aioitertools.builtins.map",
    "يويتيرتولس_بويلتينس_قائمة": "aioitertools.builtins.list",
    "يويتيرتولس_بويلتينس_كل": "aioitertools.builtins.all",
    "يويتيرتولس_بويلتينس_مجموع": "aioitertools.builtins.sum",
    "يويتيرتولس_بويلتينس_ينوميرات": "aioitertools.builtins.enumerate",
    "يويتيرتولس_مور_يتيرتولس_خذ": "aioitertools.more_itertools.take",
    "يويتيرتولس_مور_يتيرتولس_قبل_اند_بعد": "aioitertools.more_itertools.before_and_after",
    "يويتيرتولس_مور_يتيرتولس_مقطّع": "aioitertools.more_itertools.chunked",
    "يويتيرتولس_هيلبيرس_ميب_اويت": "aioitertools.helpers.maybe_await",
    "يويتيرتولس_هيلبيرس_ورديرابل": "aioitertools.helpers.Orderable",
    "يويتيرتولس_يتيرتولس_أسقط_طالما": "aioitertools.itertools.dropwhile",
    "يويتيرتولس_يتيرتولس_اضمم_الأطول": "aioitertools.itertools.zip_longest",
    "يويتيرتولس_يتيرتولس_باتشيد": "aioitertools.itertools.batched",
    "يويتيرتولس_يتيرتولس_تباديل": "aioitertools.itertools.permutations",
    "يويتيرتولس_يتيرتولس_توافيق": "aioitertools.itertools.combinations",
    "يويتيرتولس_يتيرتولس_توافيق_ويث_ريبلاسيمينت": "aioitertools.itertools.combinations_with_replacement",
    "يويتيرتولس_يتيرتولس_تي": "aioitertools.itertools.tee",
    "يويتيرتولس_يتيرتولس_جراوبي": "aioitertools.itertools.groupby",
    "يويتيرتولس_يتيرتولس_خذ_طالما": "aioitertools.itertools.takewhile",
    "يويتيرتولس_يتيرتولس_دورة": "aioitertools.itertools.cycle",
    "يويتيرتولس_يتيرتولس_راكم": "aioitertools.itertools.accumulate",
    "يويتيرتولس_يتيرتولس_ستارماب": "aioitertools.itertools.starmap",
    "يويتيرتولس_يتيرتولس_سلسلة": "aioitertools.itertools.Chain",
    "يويتيرتولس_يتيرتولس_سلسلة_فروم_يتيرابل": "aioitertools.itertools.Chain.from_iterable",
    "يويتيرتولس_يتيرتولس_شريحة_تكرار": "aioitertools.itertools.islice",
    "يويتيرتولس_يتيرتولس_ضرب": "aioitertools.itertools.product",
    "يويتيرتولس_يتيرتولس_عدد": "aioitertools.itertools.count",
    "يويتيرتولس_يتيرتولس_فيلتيرفالس": "aioitertools.itertools.filterfalse",
    "يويتيرتولس_يتيرتولس_كرر": "aioitertools.itertools.repeat",
    "يويتيرتولس_يتيرتولس_كومبريس": "aioitertools.itertools.compress",
}

AIOITERTOOLS_CONSTS = {
}

IMPORT_MODULES = ['aioitertools', 'aioitertools.asyncio', 'aioitertools.builtins', 'aioitertools.helpers', 'aioitertools.itertools', 'aioitertools.more_itertools']
IMPORT_CHECK = r"(?<![\w.])(?:aioitertools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOITERTOOLS_HELP = [
    "# aioitertools - مكتبة aioitertools للغة APL",
]

_AIOITERTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aioitertools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOITERTOOLS_CONSTS:
        return AIOITERTOOLS_CONSTS[word]
    if word in AIOITERTOOLS_FUNCS:
        return AIOITERTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOITERTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOITERTOOLS_TOKEN.sub(_aioitertools_replace, text)

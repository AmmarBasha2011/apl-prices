"""مولّد تلقائياً — مكتبة prices لـ APL.

مكتبة prices للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prices، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRICES_FUNCS = {
    "بريسيس_تاكس_فلات_تاكس": "prices.tax.flat_tax",
    "بريسيس_تاكسيد_موني_تاكسيد_موني": "prices.taxed_money.TaxedMoney",
    "بريسيس_تاكسيد_موني_تاكسيد_موني_كوانتيز": "prices.taxed_money.TaxedMoney.quantize",
    "بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى": "prices.taxed_money_range.TaxedMoneyRange",
    "بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى_ريبلاك": "prices.taxed_money_range.TaxedMoneyRange.replace",
    "بريسيس_تاكسيد_موني_مدى_تاكسيد_موني_مدى_كوانتيز": "prices.taxed_money_range.TaxedMoneyRange.quantize",
    "بريسيس_ديسكاونت_بيرسينتاج_ديسكاونت": "prices.discount.percentage_discount",
    "بريسيس_ديسكاونت_ثابت_ديسكاونت": "prices.discount.fixed_discount",
    "بريسيس_ديسكاونت_كسري_ديسكاونت": "prices.discount.fractional_discount",
    "بريسيس_موني_مدى_موني_مدى": "prices.money_range.MoneyRange",
    "بريسيس_موني_مدى_موني_مدى_ريبلاك": "prices.money_range.MoneyRange.replace",
    "بريسيس_موني_مدى_موني_مدى_كوانتيز": "prices.money_range.MoneyRange.quantize",
    "بريسيس_موني_موني": "prices.money.Money",
    "بريسيس_موني_موني_كوانتيز": "prices.money.Money.quantize",
    "بريسيس_وتيلس_مجموع": "prices.utils.sum",
}

PRICES_CONSTS = {
    "بريسيس_ديسكاونت_ROUND_DOWN": "prices.discount.ROUND_DOWN",
    "بريسيس_موني_ROUND_HALF_UP": "prices.money.ROUND_HALF_UP",
}

IMPORT_MODULES = ['prices', 'prices.discount', 'prices.money', 'prices.money_range', 'prices.tax', 'prices.taxed_money', 'prices.taxed_money_range', 'prices.utils']
IMPORT_CHECK = r"(?<![\w.])(?:prices)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRICES_HELP = [
    "# prices - مكتبة prices للغة APL",
]

_PRICES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prices_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRICES_CONSTS:
        return PRICES_CONSTS[word]
    if word in PRICES_FUNCS:
        return PRICES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRICES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRICES_TOKEN.sub(_prices_replace, text)

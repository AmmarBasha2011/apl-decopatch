"""مولّد تلقائياً — مكتبة decopatch لـ APL.

مكتبة decopatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية decopatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DECOPATCH_FUNCS = {
    "ديكوباتش_مين_إنشاء_جينيرال_كاس_مزخرف": "decopatch.main.create_general_case_decorator",
    "ديكوباتش_مين_إنشاء_كونلي_مزخرف": "decopatch.main.create_kwonly_decorator",
    "ديكوباتش_مين_إنشاء_مزخرف": "decopatch.main.create_decorator",
    "ديكوباتش_مين_إنشاء_نو_ارجس_مزخرف": "decopatch.main.create_no_args_decorator",
    "ديكوباتش_مين_فونكتيون_مزخرف": "decopatch.main.function_decorator",
    "ديكوباتش_مين_كلاس_مزخرف": "decopatch.main.class_decorator",
    "ديكوباتش_مين_مزخرف": "decopatch.main.decorator",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_I_بيثون_استثناء": "decopatch.utils_disambiguation.IPythonException",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_أول_ارج_ديسامبيجواتيون": "decopatch.utils_disambiguation.FirstArgDisambiguation",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_إنشاء_سينجل_ارج_كالابل_ور_كلاس_ديسامبيجواتور": "decopatch.utils_disambiguation.create_single_arg_callable_or_class_disambiguator",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_ديسامبيجوات_استدعاء": "decopatch.utils_disambiguation.disambiguate_call",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_ديسامبيجوات_وسينج_ينتروسبيكتيون": "decopatch.utils_disambiguation.disambiguate_using_introspection",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_كان_ارج_بي_ا_مزخرف_تارجيت": "decopatch.utils_disambiguation.can_arg_be_a_decorator_target",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_مزخرف_وساج_معلومات": "decopatch.utils_disambiguation.DecoratorUsageInfo",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_نو_بارينثيسيس": "decopatch.utils_disambiguation.no_parenthesis",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_هل_مزخرف_استدعاء": "decopatch.utils_disambiguation.is_decorator_call",
    "ديكوباتش_وتيلس_ديسامبيجواتيون_ويث_بارينثيسيس": "decopatch.utils_disambiguation.with_parenthesis",
    "ديكوباتش_وتيلس_كالس_استدعاء_ين_ابروبريات_نمط": "decopatch.utils_calls.call_in_appropriate_mode",
    "ديكوباتش_وتيلس_كالس_امبيجواوس_أول_ارجومينت_نوع_خطأ": "decopatch.utils_calls.AmbiguousFirstArgumentTypeError",
    "ديكوباتش_وتيلس_كالس_نو_بارينثيسيس_وساج": "decopatch.utils_calls.no_parenthesis_usage",
    "ديكوباتش_وتيلس_كالس_ويث_بارينثيسيس_وساج": "decopatch.utils_calls.with_parenthesis_usage",
    "ديكوباتش_وتيلس_كالس_ينفاليد_مانداتوري_ارج_خطأ": "decopatch.utils_calls.InvalidMandatoryArgError",
    "ديكوباتش_وتيلس_موديس_جلب_أول_باراميتير": "decopatch.utils_modes.get_first_parameter",
    "ديكوباتش_وتيلس_موديس_سيجناتور_معلومات": "decopatch.utils_modes.SignatureInfo",
    "ديكوباتش_وتيلس_موديس_ماك_مزخرف_سبيك": "decopatch.utils_modes.make_decorator_spec",
    "ديكوباتش_وتيلس_موديس_ماك_نيستيد_يمبل_فور_داوبليفلات_نمط": "decopatch.utils_modes.make_nested_impl_for_doubleflat_mode",
    "ديكوباتش_وتيلس_موديس_ماك_نيستيد_يمبل_فور_فلات_نمط": "decopatch.utils_modes.make_nested_impl_for_flat_mode",
    "ديكوباتش_وتيلس_موديس_يكستراكت_نمط_معلومات": "decopatch.utils_modes.extract_mode_info",
    "ديكوباتش_وتيلس_موديس_ينفاليد_سيجناتور_خطأ": "decopatch.utils_modes.InvalidSignatureError",
}

DECOPATCH_CONSTS = {
    "ديكوباتش_وتيلس_ديسامبيجواتيون_سوبورتس_ينتروسبيكتيون": "decopatch.utils_disambiguation.SUPPORTS_INTROSPECTION",
}

IMPORT_MODULES = ['decopatch', 'decopatch.main', 'decopatch.utils_calls', 'decopatch.utils_disambiguation', 'decopatch.utils_modes']
IMPORT_CHECK = r"(?<![\w.])(?:decopatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DECOPATCH_HELP = [
    "# decopatch - مكتبة decopatch للغة APL",
]

_DECOPATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _decopatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DECOPATCH_CONSTS:
        return DECOPATCH_CONSTS[word]
    if word in DECOPATCH_FUNCS:
        return DECOPATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DECOPATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DECOPATCH_TOKEN.sub(_decopatch_replace, text)

"""مولّد تلقائياً — مكتبة unicode_rbnf لـ APL.

مكتبة unicode_rbnf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unicode_rbnf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICODE_RBNF_FUNCS = {
    "ونيكود_ربنف_بلورال_روليس_بلورال_نوع": "unicode_rbnf.plural_rules.PluralType",
    "ونيكود_ربنف_بلورال_روليس_جلب_بلورال_كاتيجوري": "unicode_rbnf.plural_rules.get_plural_category",
    "ونيكود_ربنف_ديسيمال_فورمات_فورمات_ديسيمال": "unicode_rbnf.decimal_format.format_decimal",
    "ونيكود_ربنف_ينجين_بارس_حالة": "unicode_rbnf.engine.ParseState",
    "ونيكود_ربنف_ينجين_بلورال_فورمات_جزء": "unicode_rbnf.engine.PluralFormatPart",
    "ونيكود_ربنف_ينجين_بلورال_فورمات_جزء_ريندير": "unicode_rbnf.engine.PluralFormatPart.render",
    "ونيكود_ربنف_ينجين_ربنف_خطأ": "unicode_rbnf.engine.RbnfError",
    "ونيكود_ربنف_ينجين_ربنف_رول": "unicode_rbnf.engine.RbnfRule",
    "ونيكود_ربنف_ينجين_ربنف_رول_بارس": "unicode_rbnf.engine.RbnfRule.parse",
    "ونيكود_ربنف_ينجين_ربنف_رول_جزء": "unicode_rbnf.engine.RbnfRulePart",
    "ونيكود_ربنف_ينجين_ربنف_رول_ضبط": "unicode_rbnf.engine.RbnfRuleSet",
    "ونيكود_ربنف_ينجين_ربنف_رول_ضبط_جد_رول": "unicode_rbnf.engine.RbnfRuleSet.find_rule",
    "ونيكود_ربنف_ينجين_ربنف_رول_ضبط_جد_سبيسيال_رول": "unicode_rbnf.engine.RbnfRuleSet.find_special_rule",
    "ونيكود_ربنف_ينجين_ربنف_رول_ضبط_حدّث": "unicode_rbnf.engine.RbnfRuleSet.update",
    "ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول": "unicode_rbnf.engine.RbnfSpecialRule",
    "ونيكود_ربنف_ينجين_ربنف_ينجين": "unicode_rbnf.engine.RbnfEngine",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_أضف_رول": "unicode_rbnf.engine.RbnfEngine.add_rule",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_تكرار_فورمات_رقم": "unicode_rbnf.engine.RbnfEngine.iter_format_number",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_جلب_سوبورتيد_لانجواجيس": "unicode_rbnf.engine.RbnfEngine.get_supported_languages",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_حمّل_كسمل": "unicode_rbnf.engine.RbnfEngine.load_xml",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_فور_لانجواج": "unicode_rbnf.engine.RbnfEngine.for_language",
    "ونيكود_ربنف_ينجين_ربنف_ينجين_فورمات_رقم": "unicode_rbnf.engine.RbnfEngine.format_number",
    "ونيكود_ربنف_ينجين_روليسيت_نوت_فاوند_خطأ": "unicode_rbnf.engine.RulesetNotFoundError",
    "ونيكود_ربنف_ينجين_ريبلاك_رول_جزء": "unicode_rbnf.engine.ReplaceRulePart",
    "ونيكود_ربنف_ينجين_سوب_رول_جزء": "unicode_rbnf.engine.SubRulePart",
    "ونيكود_ربنف_ينجين_سوب_نوع": "unicode_rbnf.engine.SubType",
    "ونيكود_ربنف_ينجين_فورمات_بوربوس": "unicode_rbnf.engine.FormatPurpose",
    "ونيكود_ربنف_ينجين_فورمات_بوربوس_فروم_روليسيت_اسم": "unicode_rbnf.engine.FormatPurpose.from_ruleset_name",
    "ونيكود_ربنف_ينجين_فورمات_خيارات": "unicode_rbnf.engine.FormatOptions",
    "ونيكود_ربنف_ينجين_فورمات_نتيجة": "unicode_rbnf.engine.FormatResult",
    "ونيكود_ربنف_ينجين_كسري_إلى_صحيح": "unicode_rbnf.engine.fractional_to_int",
    "ونيكود_ربنف_ينجين_نص_رول_جزء": "unicode_rbnf.engine.TextRulePart",
    "ونيكود_ربنف_ينجين_نو_رول_فور_رقم_خطأ": "unicode_rbnf.engine.NoRuleForNumberError",
}

UNICODE_RBNF_CONSTS = {
    "ونيكود_ربنف_بلورال_روليس_OTHER": "unicode_rbnf.plural_rules.OTHER",
    "ونيكود_ربنف_بلورال_روليس_بلورال_نوع_ترتيبي": "unicode_rbnf.plural_rules.PluralType.ORDINAL",
    "ونيكود_ربنف_بلورال_روليس_بلورال_نوع_كاردينال": "unicode_rbnf.plural_rules.PluralType.CARDINAL",
    "ونيكود_ربنف_ديسيمال_فورمات_ROUND_HALF_EVEN": "unicode_rbnf.decimal_format.ROUND_HALF_EVEN",
    "ونيكود_ربنف_ينجين_OTHER": "unicode_rbnf.engine.OTHER",
    "ونيكود_ربنف_ينجين_افتراضي_توليرانك": "unicode_rbnf.engine.DEFAULT_TOLERANCE",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_بلورال_فورمات": "unicode_rbnf.engine.ParseState.SUB_PLURAL_FORMAT",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_روليسيت_NAME": "unicode_rbnf.engine.ParseState.SUB_RULESET_NAME",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_ريميندير": "unicode_rbnf.engine.ParseState.SUB_REMAINDER",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_كوتينت": "unicode_rbnf.engine.ParseState.SUB_QUOTIENT",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_وبتيونال_AFTER": "unicode_rbnf.engine.ParseState.SUB_OPTIONAL_AFTER",
    "ونيكود_ربنف_ينجين_بارس_حالة_SUB_وبتيونال_قبل": "unicode_rbnf.engine.ParseState.SUB_OPTIONAL_BEFORE",
    "ونيكود_ربنف_ينجين_بارس_حالة_TEXT": "unicode_rbnf.engine.ParseState.TEXT",
    "ونيكود_ربنف_ينجين_بارس_حالة_ريبلاك_روليسيت_NAME": "unicode_rbnf.engine.ParseState.REPLACE_RULESET_NAME",
    "ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_NOT_A_رقم": "unicode_rbnf.engine.RbnfSpecialRule.NOT_A_NUMBER",
    "ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_نيجاتيف_رقم": "unicode_rbnf.engine.RbnfSpecialRule.NEGATIVE_NUMBER",
    "ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_يمبروبير_فراكتيون": "unicode_rbnf.engine.RbnfSpecialRule.IMPROPER_FRACTION",
    "ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_ينفينيتي": "unicode_rbnf.engine.RbnfSpecialRule.INFINITY",
    "ونيكود_ربنف_ينجين_سوب_نوع_ريميندير": "unicode_rbnf.engine.SubType.REMAINDER",
    "ونيكود_ربنف_ينجين_سوب_نوع_كوتينت": "unicode_rbnf.engine.SubType.QUOTIENT",
    "ونيكود_ربنف_ينجين_فورمات_خيارات_بريسيرف_SOFT_هيبينس": "unicode_rbnf.engine.FormatOptions.PRESERVE_SOFT_HYPENS",
}

IMPORT_MODULES = ['unicode_rbnf', 'unicode_rbnf.decimal_format', 'unicode_rbnf.engine', 'unicode_rbnf.plural_rules']
IMPORT_CHECK = r"(?<![\w.])(?:unicode_rbnf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICODE_RBNF_HELP = [
    "# unicode_rbnf - مكتبة unicode_rbnf للغة APL",
]

_UNICODE_RBNF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unicode_rbnf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNICODE_RBNF_CONSTS:
        return UNICODE_RBNF_CONSTS[word]
    if word in UNICODE_RBNF_FUNCS:
        return UNICODE_RBNF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNICODE_RBNF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNICODE_RBNF_TOKEN.sub(_unicode_rbnf_replace, text)

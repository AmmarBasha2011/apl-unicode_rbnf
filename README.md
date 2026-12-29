Last updated: 2026-12-05

# مكتبة unicode_rbnf للغة APL

مكتبة unicode_rbnf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unicode_rbnf`.

## التثبيت

```
عمار مكتبة تحميل unicode_rbnf
```

أو من داخل مشروعك:

```apl
استورد unicode_rbnf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unicode_rbnf`، فلازم تكون متسطبة:

```
pip install unicode-rbnf
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 33، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيكود_ربنف_بلورال_روليس_بلورال_نوع` | `unicode_rbnf.plural_rules.PluralType` | دالة |
| `ونيكود_ربنف_بلورال_روليس_جلب_بلورال_كاتيجوري` | `unicode_rbnf.plural_rules.get_plural_category` | دالة |
| `ونيكود_ربنف_ديسيمال_فورمات_فورمات_ديسيمال` | `unicode_rbnf.decimal_format.format_decimal` | دالة |
| `ونيكود_ربنف_ينجين_بارس_حالة` | `unicode_rbnf.engine.ParseState` | دالة |
| `ونيكود_ربنف_ينجين_بلورال_فورمات_جزء` | `unicode_rbnf.engine.PluralFormatPart` | دالة |
| `ونيكود_ربنف_ينجين_بلورال_فورمات_جزء_ريندير` | `unicode_rbnf.engine.PluralFormatPart.render` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_خطأ` | `unicode_rbnf.engine.RbnfError` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول` | `unicode_rbnf.engine.RbnfRule` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_بارس` | `unicode_rbnf.engine.RbnfRule.parse` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_جزء` | `unicode_rbnf.engine.RbnfRulePart` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_ضبط` | `unicode_rbnf.engine.RbnfRuleSet` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_ضبط_جد_رول` | `unicode_rbnf.engine.RbnfRuleSet.find_rule` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_ضبط_جد_سبيسيال_رول` | `unicode_rbnf.engine.RbnfRuleSet.find_special_rule` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_رول_ضبط_حدّث` | `unicode_rbnf.engine.RbnfRuleSet.update` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول` | `unicode_rbnf.engine.RbnfSpecialRule` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين` | `unicode_rbnf.engine.RbnfEngine` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_أضف_رول` | `unicode_rbnf.engine.RbnfEngine.add_rule` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_تكرار_فورمات_رقم` | `unicode_rbnf.engine.RbnfEngine.iter_format_number` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_جلب_سوبورتيد_لانجواجيس` | `unicode_rbnf.engine.RbnfEngine.get_supported_languages` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_حمّل_كسمل` | `unicode_rbnf.engine.RbnfEngine.load_xml` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_فور_لانجواج` | `unicode_rbnf.engine.RbnfEngine.for_language` | دالة |
| `ونيكود_ربنف_ينجين_ربنف_ينجين_فورمات_رقم` | `unicode_rbnf.engine.RbnfEngine.format_number` | دالة |
| `ونيكود_ربنف_ينجين_روليسيت_نوت_فاوند_خطأ` | `unicode_rbnf.engine.RulesetNotFoundError` | دالة |
| `ونيكود_ربنف_ينجين_ريبلاك_رول_جزء` | `unicode_rbnf.engine.ReplaceRulePart` | دالة |
| `ونيكود_ربنف_ينجين_سوب_رول_جزء` | `unicode_rbnf.engine.SubRulePart` | دالة |
| `ونيكود_ربنف_ينجين_سوب_نوع` | `unicode_rbnf.engine.SubType` | دالة |
| `ونيكود_ربنف_ينجين_فورمات_بوربوس` | `unicode_rbnf.engine.FormatPurpose` | دالة |
| `ونيكود_ربنف_ينجين_فورمات_بوربوس_فروم_روليسيت_اسم` | `unicode_rbnf.engine.FormatPurpose.from_ruleset_name` | دالة |
| `ونيكود_ربنف_ينجين_فورمات_خيارات` | `unicode_rbnf.engine.FormatOptions` | دالة |
| `ونيكود_ربنف_ينجين_فورمات_نتيجة` | `unicode_rbnf.engine.FormatResult` | دالة |
| `ونيكود_ربنف_ينجين_كسري_إلى_صحيح` | `unicode_rbnf.engine.fractional_to_int` | دالة |
| `ونيكود_ربنف_ينجين_نص_رول_جزء` | `unicode_rbnf.engine.TextRulePart` | دالة |
| `ونيكود_ربنف_ينجين_نو_رول_فور_رقم_خطأ` | `unicode_rbnf.engine.NoRuleForNumberError` | دالة |
| `ونيكود_ربنف_بلورال_روليس_OTHER` | `unicode_rbnf.plural_rules.OTHER` | ثابت |
| `ونيكود_ربنف_بلورال_روليس_بلورال_نوع_ترتيبي` | `unicode_rbnf.plural_rules.PluralType.ORDINAL` | ثابت |
| `ونيكود_ربنف_بلورال_روليس_بلورال_نوع_كاردينال` | `unicode_rbnf.plural_rules.PluralType.CARDINAL` | ثابت |
| `ونيكود_ربنف_ديسيمال_فورمات_ROUND_HALF_EVEN` | `unicode_rbnf.decimal_format.ROUND_HALF_EVEN` | ثابت |
| `ونيكود_ربنف_ينجين_OTHER` | `unicode_rbnf.engine.OTHER` | ثابت |
| `ونيكود_ربنف_ينجين_افتراضي_توليرانك` | `unicode_rbnf.engine.DEFAULT_TOLERANCE` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_بلورال_فورمات` | `unicode_rbnf.engine.ParseState.SUB_PLURAL_FORMAT` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_روليسيت_NAME` | `unicode_rbnf.engine.ParseState.SUB_RULESET_NAME` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_ريميندير` | `unicode_rbnf.engine.ParseState.SUB_REMAINDER` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_كوتينت` | `unicode_rbnf.engine.ParseState.SUB_QUOTIENT` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_وبتيونال_AFTER` | `unicode_rbnf.engine.ParseState.SUB_OPTIONAL_AFTER` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_SUB_وبتيونال_قبل` | `unicode_rbnf.engine.ParseState.SUB_OPTIONAL_BEFORE` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_TEXT` | `unicode_rbnf.engine.ParseState.TEXT` | ثابت |
| `ونيكود_ربنف_ينجين_بارس_حالة_ريبلاك_روليسيت_NAME` | `unicode_rbnf.engine.ParseState.REPLACE_RULESET_NAME` | ثابت |
| `ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_NOT_A_رقم` | `unicode_rbnf.engine.RbnfSpecialRule.NOT_A_NUMBER` | ثابت |
| `ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_نيجاتيف_رقم` | `unicode_rbnf.engine.RbnfSpecialRule.NEGATIVE_NUMBER` | ثابت |
| `ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_يمبروبير_فراكتيون` | `unicode_rbnf.engine.RbnfSpecialRule.IMPROPER_FRACTION` | ثابت |
| `ونيكود_ربنف_ينجين_ربنف_سبيسيال_رول_ينفينيتي` | `unicode_rbnf.engine.RbnfSpecialRule.INFINITY` | ثابت |
| `ونيكود_ربنف_ينجين_سوب_نوع_ريميندير` | `unicode_rbnf.engine.SubType.REMAINDER` | ثابت |
| `ونيكود_ربنف_ينجين_سوب_نوع_كوتينت` | `unicode_rbnf.engine.SubType.QUOTIENT` | ثابت |
| `ونيكود_ربنف_ينجين_فورمات_خيارات_بريسيرف_SOFT_هيبينس` | `unicode_rbnf.engine.FormatOptions.PRESERVE_SOFT_HYPENS` | ثابت |

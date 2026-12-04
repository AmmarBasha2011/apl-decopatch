# مكتبة decopatch للغة APL

مكتبة decopatch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `decopatch`.

## التثبيت

```
عمار مكتبة تحميل decopatch
```

أو من داخل مشروعك:

```apl
استورد decopatch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `decopatch`، فلازم تكون متسطبة:

```
pip install decopatch
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديكوباتش_مين_إنشاء_جينيرال_كاس_مزخرف` | `decopatch.main.create_general_case_decorator` | دالة |
| `ديكوباتش_مين_إنشاء_كونلي_مزخرف` | `decopatch.main.create_kwonly_decorator` | دالة |
| `ديكوباتش_مين_إنشاء_مزخرف` | `decopatch.main.create_decorator` | دالة |
| `ديكوباتش_مين_إنشاء_نو_ارجس_مزخرف` | `decopatch.main.create_no_args_decorator` | دالة |
| `ديكوباتش_مين_فونكتيون_مزخرف` | `decopatch.main.function_decorator` | دالة |
| `ديكوباتش_مين_كلاس_مزخرف` | `decopatch.main.class_decorator` | دالة |
| `ديكوباتش_مين_مزخرف` | `decopatch.main.decorator` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_I_بيثون_استثناء` | `decopatch.utils_disambiguation.IPythonException` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_أول_ارج_ديسامبيجواتيون` | `decopatch.utils_disambiguation.FirstArgDisambiguation` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_إنشاء_سينجل_ارج_كالابل_ور_كلاس_ديسامبيجواتور` | `decopatch.utils_disambiguation.create_single_arg_callable_or_class_disambiguator` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_ديسامبيجوات_استدعاء` | `decopatch.utils_disambiguation.disambiguate_call` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_ديسامبيجوات_وسينج_ينتروسبيكتيون` | `decopatch.utils_disambiguation.disambiguate_using_introspection` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_كان_ارج_بي_ا_مزخرف_تارجيت` | `decopatch.utils_disambiguation.can_arg_be_a_decorator_target` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_مزخرف_وساج_معلومات` | `decopatch.utils_disambiguation.DecoratorUsageInfo` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_نو_بارينثيسيس` | `decopatch.utils_disambiguation.no_parenthesis` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_هل_مزخرف_استدعاء` | `decopatch.utils_disambiguation.is_decorator_call` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_ويث_بارينثيسيس` | `decopatch.utils_disambiguation.with_parenthesis` | دالة |
| `ديكوباتش_وتيلس_كالس_استدعاء_ين_ابروبريات_نمط` | `decopatch.utils_calls.call_in_appropriate_mode` | دالة |
| `ديكوباتش_وتيلس_كالس_امبيجواوس_أول_ارجومينت_نوع_خطأ` | `decopatch.utils_calls.AmbiguousFirstArgumentTypeError` | دالة |
| `ديكوباتش_وتيلس_كالس_نو_بارينثيسيس_وساج` | `decopatch.utils_calls.no_parenthesis_usage` | دالة |
| `ديكوباتش_وتيلس_كالس_ويث_بارينثيسيس_وساج` | `decopatch.utils_calls.with_parenthesis_usage` | دالة |
| `ديكوباتش_وتيلس_كالس_ينفاليد_مانداتوري_ارج_خطأ` | `decopatch.utils_calls.InvalidMandatoryArgError` | دالة |
| `ديكوباتش_وتيلس_موديس_جلب_أول_باراميتير` | `decopatch.utils_modes.get_first_parameter` | دالة |
| `ديكوباتش_وتيلس_موديس_سيجناتور_معلومات` | `decopatch.utils_modes.SignatureInfo` | دالة |
| `ديكوباتش_وتيلس_موديس_ماك_مزخرف_سبيك` | `decopatch.utils_modes.make_decorator_spec` | دالة |
| `ديكوباتش_وتيلس_موديس_ماك_نيستيد_يمبل_فور_داوبليفلات_نمط` | `decopatch.utils_modes.make_nested_impl_for_doubleflat_mode` | دالة |
| `ديكوباتش_وتيلس_موديس_ماك_نيستيد_يمبل_فور_فلات_نمط` | `decopatch.utils_modes.make_nested_impl_for_flat_mode` | دالة |
| `ديكوباتش_وتيلس_موديس_يكستراكت_نمط_معلومات` | `decopatch.utils_modes.extract_mode_info` | دالة |
| `ديكوباتش_وتيلس_موديس_ينفاليد_سيجناتور_خطأ` | `decopatch.utils_modes.InvalidSignatureError` | دالة |
| `ديكوباتش_وتيلس_ديسامبيجواتيون_سوبورتس_ينتروسبيكتيون` | `decopatch.utils_disambiguation.SUPPORTS_INTROSPECTION` | ثابت |

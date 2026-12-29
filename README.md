Last updated: 2026-12-04

# مكتبة strip_hints للغة APL

مكتبة strip_hints للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `strip_hints`.

## التثبيت

```
عمار مكتبة تحميل strip_hints
```

أو من داخل مشروعك:

```apl
استورد strip_hints
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `strip_hints`، فلازم تكون متسطبة:

```
pip install strip-hints
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 55، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستريب_هينتس_توكين_قائمة_برينت_قائمة_من_توكين_ليستس` | `strip_hints.token_list.print_list_of_token_lists` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين` | `strip_hints.token_list.Token` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_إلى_وهيتيسباك` | `strip_hints.token_list.Token.to_whitespace` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_سيمبل_ريبر` | `strip_hints.token_list.Token.simple_repr` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_فول_ريبر` | `strip_hints.token_list.Token.full_repr` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة` | `strip_hints.token_list.TokenList` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_إلى_ساورك` | `strip_hints.token_list.TokenList.to_source` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_ريدلين_ينتيرفاك` | `strip_hints.token_list.TokenList.read_from_readline_interface` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_ملف` | `strip_hints.token_list.TokenList.read_from_file` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_نص` | `strip_hints.token_list.TokenList.read_from_string` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_تكرار_ويث_سكيبس` | `strip_hints.token_list.TokenList.iter_with_skips` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_سيمبل_ريبر` | `strip_hints.token_list.TokenList.simple_repr` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_ضبط_فروم_يتيرابليس` | `strip_hints.token_list.TokenList.set_from_iterables` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_فول_ريبر` | `strip_hints.token_list.TokenList.full_repr` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_قسّم` | `strip_hints.token_list.TokenList.split` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_قائمة_ونتوكينيز` | `strip_hints.token_list.TokenList.untokenize` | دالة |
| `ستريب_هينتس_توكين_قائمة_توكين_هل_وب` | `strip_hints.token_list.Token.is_op` | دالة |
| `ستريب_هينتس_توكين_قائمة_جلب_تيكستفيل_تدفق` | `strip_hints.token_list.get_textfile_stream` | دالة |
| `ستريب_هينتس_توكين_قائمة_جلب_نص_تدفق` | `strip_hints.token_list.get_string_stream` | دالة |
| `ستريب_هينتس_توكين_قائمة_ستريب_هينتس_استثناء` | `strip_hints.token_list.StripHintsException` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_بارس_كوماند_سطر` | `strip_hints.strip_hints_main.parse_command_line` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_بروسيس_كوماند_سطر` | `strip_hints.strip_hints_main.process_command_line` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_تشيك_بارسيس` | `strip_hints.strip_hints_main.check_parses` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_ستريب_عند_يمبورت` | `strip_hints.strip_hints_main.strip_on_import` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_ستريب_ملف_إلى_نص` | `strip_hints.strip_hints_main.strip_file_to_string` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_ستريب_نص_إلى_نص` | `strip_hints.strip_hints_main.strip_string_to_string` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير` | `strip_hints.strip_hints_main.HintStripper` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_اناسيجن` | `strip_hints.strip_hints_main.HintStripper.process_annassign` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_باراميتيرس` | `strip_hints.strip_hints_main.HintStripper.process_parameters` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_ريتورن_جزء` | `strip_hints.strip_hints_main.HintStripper.process_return_part` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_سينجل_باراميتير` | `strip_hints.strip_hints_main.HintStripper.process_single_parameter` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_فونكديف_ويثاوت_سويت` | `strip_hints.strip_hints_main.HintStripper.process_funcdef_without_suite` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_تشيك_وهيتيد_اوت_سطر_بريكس` | `strip_hints.strip_hints_main.HintStripper.check_whited_out_line_breaks` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_توكين_قائمة` | `strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_TokenList` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_ملف` | `strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_file` | دالة |
| `ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_نص` | `strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_string` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_أضف_يمبورتس` | `strip_hints.class_annotations.add_imports` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_اسم_مطابقات` | `strip_hints.class_annotations.name_matches` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_بارس_كيب_ناميس` | `strip_hints.class_annotations.parse_keep_names` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_دوتيد_اسم` | `strip_hints.class_annotations.dotted_name` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_ريسولف` | `strip_hints.class_annotations.resolve` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_سيجنيفيكانت_توكينس` | `strip_hints.class_annotations.significant_tokens` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_قسّم_عند_كوماس` | `strip_hints.class_annotations.split_on_commas` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_كلاس_باسيس` | `strip_hints.class_annotations.class_bases` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_كلاس_ماتشير` | `strip_hints.class_annotations.ClassMatcher` | دالة |
| `ستريب_هينتس_كلاس_انوتاتيونس_كلاس_ماتشير_ستارتس_كيبت_بودي` | `strip_hints.class_annotations.ClassMatcher.starts_kept_body` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_بي_3_ريجيستير_ستريبير_فون` | `strip_hints.import_hooks_py3.register_stripper_fun` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير` | `strip_hints.import_hooks_py3.StripHintsSourceLoader` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير_جلب_بيانات` | `strip_hints.import_hooks_py3.StripHintsSourceLoader.get_data` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير_جلب_فيلينام` | `strip_hints.import_hooks_py3.StripHintsSourceLoader.get_filename` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_بي_3_ينستال` | `strip_hints.import_hooks_py3.install` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_ريجيستير_ستريبير_فون` | `strip_hints.import_hooks.register_stripper_fun` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير` | `strip_hints.import_hooks.StripHintsImporter` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير_جد_مودول` | `strip_hints.import_hooks.StripHintsImporter.find_module` | دالة |
| `ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير_حمّل_مودول` | `strip_hints.import_hooks.StripHintsImporter.load_module` | دالة |
| `ستريب_هينتس_DEBUG` | `strip_hints.DEBUG` | ثابت |
| `ستريب_هينتس_STRIP_HINTS_OFF_كومينت` | `strip_hints.STRIP_HINTS_OFF_COMMENT` | ثابت |
| `ستريب_هينتس_STRIP_HINTS_ON_كومينت` | `strip_hints.STRIP_HINTS_ON_COMMENT` | ثابت |
| `ستريب_هينتس_ستريب_هينتس_مين_DEBUG` | `strip_hints.strip_hints_main.DEBUG` | ثابت |
| `ستريب_هينتس_ستريب_هينتس_مين_STRIP_HINTS_OFF_كومينت` | `strip_hints.strip_hints_main.STRIP_HINTS_OFF_COMMENT` | ثابت |
| `ستريب_هينتس_ستريب_هينتس_مين_STRIP_HINTS_ON_كومينت` | `strip_hints.strip_hints_main.STRIP_HINTS_ON_COMMENT` | ثابت |

"""مولّد تلقائياً — مكتبة strip_hints لـ APL.

مكتبة strip_hints للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strip_hints، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRIP_HINTS_FUNCS = {
    "ستريب_هينتس_توكين_قائمة_برينت_قائمة_من_توكين_ليستس": "strip_hints.token_list.print_list_of_token_lists",
    "ستريب_هينتس_توكين_قائمة_توكين": "strip_hints.token_list.Token",
    "ستريب_هينتس_توكين_قائمة_توكين_إلى_وهيتيسباك": "strip_hints.token_list.Token.to_whitespace",
    "ستريب_هينتس_توكين_قائمة_توكين_سيمبل_ريبر": "strip_hints.token_list.Token.simple_repr",
    "ستريب_هينتس_توكين_قائمة_توكين_فول_ريبر": "strip_hints.token_list.Token.full_repr",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة": "strip_hints.token_list.TokenList",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_إلى_ساورك": "strip_hints.token_list.TokenList.to_source",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_ريدلين_ينتيرفاك": "strip_hints.token_list.TokenList.read_from_readline_interface",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_ملف": "strip_hints.token_list.TokenList.read_from_file",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_اقرأ_فروم_نص": "strip_hints.token_list.TokenList.read_from_string",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_تكرار_ويث_سكيبس": "strip_hints.token_list.TokenList.iter_with_skips",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_سيمبل_ريبر": "strip_hints.token_list.TokenList.simple_repr",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_ضبط_فروم_يتيرابليس": "strip_hints.token_list.TokenList.set_from_iterables",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_فول_ريبر": "strip_hints.token_list.TokenList.full_repr",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_قسّم": "strip_hints.token_list.TokenList.split",
    "ستريب_هينتس_توكين_قائمة_توكين_قائمة_ونتوكينيز": "strip_hints.token_list.TokenList.untokenize",
    "ستريب_هينتس_توكين_قائمة_توكين_هل_وب": "strip_hints.token_list.Token.is_op",
    "ستريب_هينتس_توكين_قائمة_جلب_تيكستفيل_تدفق": "strip_hints.token_list.get_textfile_stream",
    "ستريب_هينتس_توكين_قائمة_جلب_نص_تدفق": "strip_hints.token_list.get_string_stream",
    "ستريب_هينتس_توكين_قائمة_ستريب_هينتس_استثناء": "strip_hints.token_list.StripHintsException",
    "ستريب_هينتس_ستريب_هينتس_مين_بارس_كوماند_سطر": "strip_hints.strip_hints_main.parse_command_line",
    "ستريب_هينتس_ستريب_هينتس_مين_بروسيس_كوماند_سطر": "strip_hints.strip_hints_main.process_command_line",
    "ستريب_هينتس_ستريب_هينتس_مين_تشيك_بارسيس": "strip_hints.strip_hints_main.check_parses",
    "ستريب_هينتس_ستريب_هينتس_مين_ستريب_عند_يمبورت": "strip_hints.strip_hints_main.strip_on_import",
    "ستريب_هينتس_ستريب_هينتس_مين_ستريب_ملف_إلى_نص": "strip_hints.strip_hints_main.strip_file_to_string",
    "ستريب_هينتس_ستريب_هينتس_مين_ستريب_نص_إلى_نص": "strip_hints.strip_hints_main.strip_string_to_string",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير": "strip_hints.strip_hints_main.HintStripper",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_اناسيجن": "strip_hints.strip_hints_main.HintStripper.process_annassign",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_باراميتيرس": "strip_hints.strip_hints_main.HintStripper.process_parameters",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_ريتورن_جزء": "strip_hints.strip_hints_main.HintStripper.process_return_part",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_سينجل_باراميتير": "strip_hints.strip_hints_main.HintStripper.process_single_parameter",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_بروسيس_فونكديف_ويثاوت_سويت": "strip_hints.strip_hints_main.HintStripper.process_funcdef_without_suite",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_تشيك_وهيتيد_اوت_سطر_بريكس": "strip_hints.strip_hints_main.HintStripper.check_whited_out_line_breaks",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_توكين_قائمة": "strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_TokenList",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_ملف": "strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_file",
    "ستريب_هينتس_ستريب_هينتس_مين_هينت_ستريبير_ستريب_نوع_هينتس_فروم_نص": "strip_hints.strip_hints_main.HintStripper.strip_type_hints_from_string",
    "ستريب_هينتس_كلاس_انوتاتيونس_أضف_يمبورتس": "strip_hints.class_annotations.add_imports",
    "ستريب_هينتس_كلاس_انوتاتيونس_اسم_مطابقات": "strip_hints.class_annotations.name_matches",
    "ستريب_هينتس_كلاس_انوتاتيونس_بارس_كيب_ناميس": "strip_hints.class_annotations.parse_keep_names",
    "ستريب_هينتس_كلاس_انوتاتيونس_دوتيد_اسم": "strip_hints.class_annotations.dotted_name",
    "ستريب_هينتس_كلاس_انوتاتيونس_ريسولف": "strip_hints.class_annotations.resolve",
    "ستريب_هينتس_كلاس_انوتاتيونس_سيجنيفيكانت_توكينس": "strip_hints.class_annotations.significant_tokens",
    "ستريب_هينتس_كلاس_انوتاتيونس_قسّم_عند_كوماس": "strip_hints.class_annotations.split_on_commas",
    "ستريب_هينتس_كلاس_انوتاتيونس_كلاس_باسيس": "strip_hints.class_annotations.class_bases",
    "ستريب_هينتس_كلاس_انوتاتيونس_كلاس_ماتشير": "strip_hints.class_annotations.ClassMatcher",
    "ستريب_هينتس_كلاس_انوتاتيونس_كلاس_ماتشير_ستارتس_كيبت_بودي": "strip_hints.class_annotations.ClassMatcher.starts_kept_body",
    "ستريب_هينتس_يمبورت_هوكس_بي_3_ريجيستير_ستريبير_فون": "strip_hints.import_hooks_py3.register_stripper_fun",
    "ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير": "strip_hints.import_hooks_py3.StripHintsSourceLoader",
    "ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير_جلب_بيانات": "strip_hints.import_hooks_py3.StripHintsSourceLoader.get_data",
    "ستريب_هينتس_يمبورت_هوكس_بي_3_ستريب_هينتس_ساورك_لودير_جلب_فيلينام": "strip_hints.import_hooks_py3.StripHintsSourceLoader.get_filename",
    "ستريب_هينتس_يمبورت_هوكس_بي_3_ينستال": "strip_hints.import_hooks_py3.install",
    "ستريب_هينتس_يمبورت_هوكس_ريجيستير_ستريبير_فون": "strip_hints.import_hooks.register_stripper_fun",
    "ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير": "strip_hints.import_hooks.StripHintsImporter",
    "ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير_جد_مودول": "strip_hints.import_hooks.StripHintsImporter.find_module",
    "ستريب_هينتس_يمبورت_هوكس_ستريب_هينتس_يمبورتير_حمّل_مودول": "strip_hints.import_hooks.StripHintsImporter.load_module",
}

STRIP_HINTS_CONSTS = {
    "ستريب_هينتس_DEBUG": "strip_hints.DEBUG",
    "ستريب_هينتس_STRIP_HINTS_OFF_كومينت": "strip_hints.STRIP_HINTS_OFF_COMMENT",
    "ستريب_هينتس_STRIP_HINTS_ON_كومينت": "strip_hints.STRIP_HINTS_ON_COMMENT",
    "ستريب_هينتس_ستريب_هينتس_مين_DEBUG": "strip_hints.strip_hints_main.DEBUG",
    "ستريب_هينتس_ستريب_هينتس_مين_STRIP_HINTS_OFF_كومينت": "strip_hints.strip_hints_main.STRIP_HINTS_OFF_COMMENT",
    "ستريب_هينتس_ستريب_هينتس_مين_STRIP_HINTS_ON_كومينت": "strip_hints.strip_hints_main.STRIP_HINTS_ON_COMMENT",
}

IMPORT_MODULES = ['strip_hints', 'strip_hints.class_annotations', 'strip_hints.import_hooks', 'strip_hints.import_hooks_py3', 'strip_hints.strip_hints_main', 'strip_hints.token_list']
IMPORT_CHECK = r"(?<![\w.])(?:strip_hints)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRIP_HINTS_HELP = [
    "# strip_hints - مكتبة strip_hints للغة APL",
]

_STRIP_HINTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strip_hints_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRIP_HINTS_CONSTS:
        return STRIP_HINTS_CONSTS[word]
    if word in STRIP_HINTS_FUNCS:
        return STRIP_HINTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRIP_HINTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRIP_HINTS_TOKEN.sub(_strip_hints_replace, text)

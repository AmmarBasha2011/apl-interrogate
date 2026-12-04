"""مولّد تلقائياً — مكتبة interrogate لـ APL.

مكتبة interrogate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية interrogate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTERROGATE_FUNCS = {
    "ينتيروجات_إعداد_اقرأ_إعداد_ملف": "interrogate.config.read_config_file",
    "ينتيروجات_إعداد_بارس_بيبروجيكت_تومل": "interrogate.config.parse_pyproject_toml",
    "ينتيروجات_إعداد_بارس_سيتوب_كفج": "interrogate.config.parse_setup_cfg",
    "ينتيروجات_إعداد_جد_بروجيكت_إعداد": "interrogate.config.find_project_config",
    "ينتيروجات_إعداد_جد_بروجيكت_روت": "interrogate.config.find_project_root",
    "ينتيروجات_إعداد_سانيتيز_قائمة_قيم": "interrogate.config.sanitize_list_values",
    "ينتيروجات_إعداد_ينتيروجات_إعداد": "interrogate.config.InterrogateConfig",
    "ينتيروجات_بادج_جين_إنشاء": "interrogate.badge_gen.create",
    "ينتيروجات_بادج_جين_جلب_بادج": "interrogate.badge_gen.get_badge",
    "ينتيروجات_بادج_جين_جلب_كولور": "interrogate.badge_gen.get_color",
    "ينتيروجات_بادج_جين_ساف_بادج": "interrogate.badge_gen.save_badge",
    "ينتيروجات_بادج_جين_شاولد_جينيرات_بادج": "interrogate.badge_gen.should_generate_badge",
    "ينتيروجات_فيسيت_كوف_نود": "interrogate.visit.CovNode",
    "ينتيروجات_فيسيت_كوفيراج_فيسيتور": "interrogate.visit.CoverageVisitor",
    "ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "interrogate.visit.CoverageVisitor.visit_AsyncFunctionDef",
    "ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_فونكتيون_ديف": "interrogate.visit.CoverageVisitor.visit_FunctionDef",
    "ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_كلاس_ديف": "interrogate.visit.CoverageVisitor.visit_ClassDef",
    "ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_مودول": "interrogate.visit.CoverageVisitor.visit_Module",
    "ينتيروجات_كوفيراج_أساس_ينتيروجات_نتيجة": "interrogate.coverage.BaseInterrogateResult",
    "ينتيروجات_كوفيراج_ينتيروجات_ريسولتس": "interrogate.coverage.InterrogateResults",
    "ينتيروجات_كوفيراج_ينتيروجات_ريسولتس_كومبين": "interrogate.coverage.InterrogateResults.combine",
    "ينتيروجات_كوفيراج_ينتيروجات_كوفيراج": "interrogate.coverage.InterrogateCoverage",
    "ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_برينت_ريسولتس": "interrogate.coverage.InterrogateCoverage.print_results",
    "ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_جلب_فيليناميس_فروم_باثس": "interrogate.coverage.InterrogateCoverage.get_filenames_from_paths",
    "ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_جلب_كوفيراج": "interrogate.coverage.InterrogateCoverage.get_coverage",
    "ينتيروجات_كوفيراج_ينتيروجات_ملف_نتيجة": "interrogate.coverage.InterrogateFileResult",
    "ينتيروجات_كوفيراج_ينتيروجات_ملف_نتيجة_كومبين": "interrogate.coverage.InterrogateFileResult.combine",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير": "interrogate.utils.OutputFormatter",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير_جلب_تابل_فورماتير": "interrogate.utils.OutputFormatter.get_table_formatter",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير_شاولد_ماركوب": "interrogate.utils.OutputFormatter.should_markup",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير_ضبط_ديتيليد_ماركوب": "interrogate.utils.OutputFormatter.set_detailed_markup",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير_ضبط_سوماري_ماركوب": "interrogate.utils.OutputFormatter.set_summary_markup",
    "ينتيروجات_وتيلس_بارس_ريجيكس": "interrogate.utils.parse_regex",
    "ينتيروجات_وتيلس_جلب_كومون_أساس": "interrogate.utils.get_common_base",
    "ينتيروجات_وتيلس_سمارت_افتح": "interrogate.utils.smart_open",
}

INTERROGATE_CONSTS = {
    "ينتيروجات_بادج_جين_افتراضي_فيلينام": "interrogate.badge_gen.DEFAULT_FILENAME",
    "ينتيروجات_وتيلس_IS_نوافذ": "interrogate.utils.IS_WINDOWS",
    "ينتيروجات_وتيلس_اوتبوت_فورماتير_تيرمينال_WIDTH": "interrogate.utils.OutputFormatter.TERMINAL_WIDTH",
}

IMPORT_MODULES = ['interrogate', 'interrogate.badge_gen', 'interrogate.config', 'interrogate.coverage', 'interrogate.utils', 'interrogate.visit']
IMPORT_CHECK = r"(?<![\w.])(?:interrogate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTERROGATE_HELP = [
    "# interrogate - مكتبة interrogate للغة APL",
]

_INTERROGATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _interrogate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTERROGATE_CONSTS:
        return INTERROGATE_CONSTS[word]
    if word in INTERROGATE_FUNCS:
        return INTERROGATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTERROGATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTERROGATE_TOKEN.sub(_interrogate_replace, text)

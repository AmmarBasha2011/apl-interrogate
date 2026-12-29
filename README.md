Last updated: 2026-12-04

# مكتبة interrogate للغة APL

مكتبة interrogate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `interrogate`.

## التثبيت

```
عمار مكتبة تحميل interrogate
```

أو من داخل مشروعك:

```apl
استورد interrogate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `interrogate`، فلازم تكون متسطبة:

```
pip install interrogate
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 35، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتيروجات_إعداد_اقرأ_إعداد_ملف` | `interrogate.config.read_config_file` | دالة |
| `ينتيروجات_إعداد_بارس_بيبروجيكت_تومل` | `interrogate.config.parse_pyproject_toml` | دالة |
| `ينتيروجات_إعداد_بارس_سيتوب_كفج` | `interrogate.config.parse_setup_cfg` | دالة |
| `ينتيروجات_إعداد_جد_بروجيكت_إعداد` | `interrogate.config.find_project_config` | دالة |
| `ينتيروجات_إعداد_جد_بروجيكت_روت` | `interrogate.config.find_project_root` | دالة |
| `ينتيروجات_إعداد_سانيتيز_قائمة_قيم` | `interrogate.config.sanitize_list_values` | دالة |
| `ينتيروجات_إعداد_ينتيروجات_إعداد` | `interrogate.config.InterrogateConfig` | دالة |
| `ينتيروجات_بادج_جين_إنشاء` | `interrogate.badge_gen.create` | دالة |
| `ينتيروجات_بادج_جين_جلب_بادج` | `interrogate.badge_gen.get_badge` | دالة |
| `ينتيروجات_بادج_جين_جلب_كولور` | `interrogate.badge_gen.get_color` | دالة |
| `ينتيروجات_بادج_جين_ساف_بادج` | `interrogate.badge_gen.save_badge` | دالة |
| `ينتيروجات_بادج_جين_شاولد_جينيرات_بادج` | `interrogate.badge_gen.should_generate_badge` | دالة |
| `ينتيروجات_فيسيت_كوف_نود` | `interrogate.visit.CovNode` | دالة |
| `ينتيروجات_فيسيت_كوفيراج_فيسيتور` | `interrogate.visit.CoverageVisitor` | دالة |
| `ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `interrogate.visit.CoverageVisitor.visit_AsyncFunctionDef` | دالة |
| `ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_فونكتيون_ديف` | `interrogate.visit.CoverageVisitor.visit_FunctionDef` | دالة |
| `ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_كلاس_ديف` | `interrogate.visit.CoverageVisitor.visit_ClassDef` | دالة |
| `ينتيروجات_فيسيت_كوفيراج_فيسيتور_فيسيت_مودول` | `interrogate.visit.CoverageVisitor.visit_Module` | دالة |
| `ينتيروجات_كوفيراج_أساس_ينتيروجات_نتيجة` | `interrogate.coverage.BaseInterrogateResult` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_ريسولتس` | `interrogate.coverage.InterrogateResults` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_ريسولتس_كومبين` | `interrogate.coverage.InterrogateResults.combine` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_كوفيراج` | `interrogate.coverage.InterrogateCoverage` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_برينت_ريسولتس` | `interrogate.coverage.InterrogateCoverage.print_results` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_جلب_فيليناميس_فروم_باثس` | `interrogate.coverage.InterrogateCoverage.get_filenames_from_paths` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_كوفيراج_جلب_كوفيراج` | `interrogate.coverage.InterrogateCoverage.get_coverage` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_ملف_نتيجة` | `interrogate.coverage.InterrogateFileResult` | دالة |
| `ينتيروجات_كوفيراج_ينتيروجات_ملف_نتيجة_كومبين` | `interrogate.coverage.InterrogateFileResult.combine` | دالة |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير` | `interrogate.utils.OutputFormatter` | دالة |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير_جلب_تابل_فورماتير` | `interrogate.utils.OutputFormatter.get_table_formatter` | دالة |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير_شاولد_ماركوب` | `interrogate.utils.OutputFormatter.should_markup` | دالة |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير_ضبط_ديتيليد_ماركوب` | `interrogate.utils.OutputFormatter.set_detailed_markup` | دالة |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير_ضبط_سوماري_ماركوب` | `interrogate.utils.OutputFormatter.set_summary_markup` | دالة |
| `ينتيروجات_وتيلس_بارس_ريجيكس` | `interrogate.utils.parse_regex` | دالة |
| `ينتيروجات_وتيلس_جلب_كومون_أساس` | `interrogate.utils.get_common_base` | دالة |
| `ينتيروجات_وتيلس_سمارت_افتح` | `interrogate.utils.smart_open` | دالة |
| `ينتيروجات_بادج_جين_افتراضي_فيلينام` | `interrogate.badge_gen.DEFAULT_FILENAME` | ثابت |
| `ينتيروجات_وتيلس_IS_نوافذ` | `interrogate.utils.IS_WINDOWS` | ثابت |
| `ينتيروجات_وتيلس_اوتبوت_فورماتير_تيرمينال_WIDTH` | `interrogate.utils.OutputFormatter.TERMINAL_WIDTH` | ثابت |

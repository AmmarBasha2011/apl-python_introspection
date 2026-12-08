"""مولّد تلقائياً — مكتبة python_introspection لـ APL.

مكتبة python_introspection للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_introspection، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_INTROSPECTION_FUNCS = {
    "بيثون_ينتروسبيكتيون_بيثون_ينتيربريتير": "python_introspection.PythonInterpreter",
    "بيثون_ينتروسبيكتيون_بيثون_ينتيربريتير_جينيرات_بويلد_ديتيلس": "python_introspection.PythonInterpreter.generate_build_details",
    "بيثون_ينتروسبيكتيون_سكريبتس_جينيرات_بويلد_ديتيلس_جلب_قاموس_مفتاح": "python_introspection.scripts.generate-build-details.get_dict_key",
    "بيثون_ينتروسبيكتيون_سكريبتس_جينيرات_بويلد_ديتيلس_جينيرات_بيانات": "python_introspection.scripts.generate-build-details.generate_data",
    "بيثون_ينتروسبيكتيون_سكريبتس_جينيرات_بويلد_ديتيلس_فيرسيون_معلومات_إلى_قاموس": "python_introspection.scripts.generate-build-details.version_info_to_dict",
    "بيثون_ينتروسبيكتيون_سكريبتس_جينيرات_بويلد_ديتيلس_ماك_باثس_ريلاتيف": "python_introspection.scripts.generate-build-details.make_paths_relative",
    "بيثون_ينتروسبيكتيون_سكريبتس_جينيرات_بويلد_ديتيلس_مين": "python_introspection.scripts.generate-build-details.main",
    "بيثون_ينتروسبيكتيون_ينتروسبيكتيون_خطأ": "python_introspection.IntrospectionError",
    "بيثون_ينتروسبيكتيون_ينتروسبيكتيون_كوماند_خطأ": "python_introspection.IntrospectionCommandError",
}

PYTHON_INTROSPECTION_CONSTS = {
}

IMPORT_MODULES = ['python_introspection', 'python_introspection.scripts.generate-build-details']
IMPORT_CHECK = r"(?<![\w.])(?:python_introspection)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_INTROSPECTION_HELP = [
    "# python_introspection - مكتبة python_introspection للغة APL",
]

_PYTHON_INTROSPECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_introspection_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_INTROSPECTION_CONSTS:
        return PYTHON_INTROSPECTION_CONSTS[word]
    if word in PYTHON_INTROSPECTION_FUNCS:
        return PYTHON_INTROSPECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_INTROSPECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_INTROSPECTION_TOKEN.sub(_python_introspection_replace, text)

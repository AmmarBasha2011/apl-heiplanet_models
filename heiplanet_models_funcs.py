"""مولّد تلقائياً — مكتبة heiplanet_models لـ APL.

مكتبة heiplanet_models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية heiplanet_models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HEIPLANET_MODELS_FUNCS = {
    "هيبلانيت_موديلس_جموديل_J_موديل_بيانات": "heiplanet_models.Jmodel.JModelData",
    "هيبلانيت_موديلس_جموديل_اقرأ_افتراضي_إعداد": "heiplanet_models.Jmodel.read_default_config",
    "هيبلانيت_موديلس_جموديل_اقرأ_ينبوت_بيانات": "heiplanet_models.Jmodel.read_input_data",
    "هيبلانيت_موديلس_جموديل_ستور_اوتبوت_بيانات": "heiplanet_models.Jmodel.store_output_data",
    "هيبلانيت_موديلس_جموديل_سيتوب_موديلداتا": "heiplanet_models.Jmodel.setup_modeldata",
    "هيبلانيت_موديلس_جموديل_شغّل_موديل": "heiplanet_models.Jmodel.run_model",
    "هيبلانيت_موديلس_كومبوتاتيون_جراف_كومبوتاتيون_جراف": "heiplanet_models.computation_graph.ComputationGraph",
    "هيبلانيت_موديلس_كومبوتاتيون_جراف_كومبوتاتيون_جراف_فروم_إعداد": "heiplanet_models.computation_graph.ComputationGraph.from_config",
    "هيبلانيت_موديلس_كومبوتاتيون_جراف_كومبوتاتيون_جراف_فيسواليز": "heiplanet_models.computation_graph.ComputationGraph.visualize",
    "هيبلانيت_موديلس_كومبوتاتيون_جراف_كومبوتاتيون_جراف_يكسيكوت": "heiplanet_models.computation_graph.ComputationGraph.execute",
    "هيبلانيت_موديلس_وتيلس_اقرأ_جيوداتا": "heiplanet_models.utils.read_geodata",
    "هيبلانيت_موديلس_وتيلس_حمّل_اسم_فروم_مودول": "heiplanet_models.utils.load_name_from_module",
    "هيبلانيت_موديلس_وتيلس_حمّل_مودول": "heiplanet_models.utils.load_module",
    "هيبلانيت_موديلس_وتيلس_ديتيكت_كسر": "heiplanet_models.utils.detect_csr",
}

HEIPLANET_MODELS_CONSTS = {
}

IMPORT_MODULES = ['heiplanet_models', 'heiplanet_models.Jmodel', 'heiplanet_models.computation_graph', 'heiplanet_models.utils']
IMPORT_CHECK = r"(?<![\w.])(?:heiplanet_models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HEIPLANET_MODELS_HELP = [
    "# heiplanet_models - مكتبة heiplanet_models للغة APL",
]

_HEIPLANET_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _heiplanet_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HEIPLANET_MODELS_CONSTS:
        return HEIPLANET_MODELS_CONSTS[word]
    if word in HEIPLANET_MODELS_FUNCS:
        return HEIPLANET_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HEIPLANET_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HEIPLANET_MODELS_TOKEN.sub(_heiplanet_models_replace, text)

"""مولّد تلقائياً — مكتبة authbarn لـ APL.

مكتبة AuthBarn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية AuthBarn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTHBARN_FUNCS = {
    "اوث_بارن_إعداد_اكتب_كريدينتيالس_إلى_ينف": "AuthBarn.config.write_credentials_to_env",
    "اوث_بارن_إعداد_جلب_كريدينتيالس_فروم_ينف": "AuthBarn.config.get_credentials_from_env",
    "اوث_بارن_إعداد_سيتوب_دب_1": "AuthBarn.config.setup_db1",
    "اوث_بارن_إعداد_كونيكت_دب": "AuthBarn.config.connect_db",
    "اوث_بارن_إعداد_ينسور_جسون_يكسيستس": "AuthBarn.config.ensure_json_exists",
    "اوث_بارن_اوث_بارن_اكتيون": "AuthBarn.AuthBarn.Action",
    "اوث_بارن_اوث_بارن_اكتيون_أضف_بولك_وسير": "AuthBarn.AuthBarn.Action.add_bulk_user",
    "اوث_بارن_اوث_بارن_اكتيون_أضف_رول": "AuthBarn.AuthBarn.Action.add_role",
    "اوث_بارن_اوث_بارن_اكتيون_أضف_وسير": "AuthBarn.AuthBarn.Action.add_user",
    "اوث_بارن_اوث_بارن_اكتيون_احذف_رول": "AuthBarn.AuthBarn.Action.remove_role",
    "اوث_بارن_اوث_بارن_اكتيون_احذف_وسير": "AuthBarn.AuthBarn.Action.remove_user",
    "اوث_بارن_اوث_بارن_اكتيون_ريكوير_بيرميسيون": "AuthBarn.AuthBarn.Action.require_permission",
    "اوث_بارن_اوث_بارن_اكتيون_ساف_جسون": "AuthBarn.AuthBarn.Action.save_json",
    "اوث_بارن_اوث_بارن_اكتيون_عرض_وسير_معلومات": "AuthBarn.AuthBarn.Action.view_user_info",
    "اوث_بارن_اوث_بارن_اكتيون_فيريفيبيرميسيونس": "AuthBarn.AuthBarn.Action.verifypermissions",
    "اوث_بارن_اوث_بارن_الريدي_يكسيست": "AuthBarn.AuthBarn.AlreadyExist",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون": "AuthBarn.AuthBarn.Authentication",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_جينيرات_توكين": "AuthBarn.AuthBarn.Authentication.generate_token",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_ريجيستير": "AuthBarn.AuthBarn.Authentication.register",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_ريسيت_باسورد": "AuthBarn.AuthBarn.Authentication.reset_password",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_سجل": "AuthBarn.AuthBarn.Authentication.log",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_فيريفي_باسورد": "AuthBarn.AuthBarn.Authentication.verify_password",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_لوجين": "AuthBarn.AuthBarn.Authentication.login",
    "اوث_بارن_اوث_بارن_اوثينتيكاتيون_هاشيد_باسورد": "AuthBarn.AuthBarn.Authentication.hashed_password",
    "اوث_بارن_اوث_بارن_بيرميسيون_دينيد": "AuthBarn.AuthBarn.PermissionDenied",
    "اوث_بارن_اوث_بارن_حمّل_جسون": "AuthBarn.AuthBarn.load_json",
    "اوث_بارن_اوث_بارن_نوت_فاوند": "AuthBarn.AuthBarn.NotFound",
    "اوث_بارن_اوث_بارن_وسيرنام_نوت_فاوند": "AuthBarn.AuthBarn.UsernameNotFound",
    "اوث_بارن_اوث_بارن_ونديفينيد": "AuthBarn.AuthBarn.Undefined",
    "اوث_بارن_اوث_بارن_ينكوريكت_باسورد": "AuthBarn.AuthBarn.IncorrectPassword",
}

AUTHBARN_CONSTS = {
    "اوث_بارن_LOG_DIR": "AuthBarn.LOG_DIR",
    "اوث_بارن_USERS_LOG_FILE": "AuthBarn.USERS_LOG_FILE",
    "اوث_بارن_إعداد_LOG_DIR": "AuthBarn.config.LOG_DIR",
    "اوث_بارن_إعداد_USERS_LOG_FILE": "AuthBarn.config.USERS_LOG_FILE",
    "اوث_بارن_إعداد_بيرميسيون_FILE": "AuthBarn.config.PERMISSION_FILE",
    "اوث_بارن_إعداد_جينيرال_INFO_FILE": "AuthBarn.config.GENERAL_INFO_FILE",
    "اوث_بارن_إعداد_وسيرداتا_DIR": "AuthBarn.config.USERDATA_DIR",
    "اوث_بارن_إعداد_وسيرداتا_FILE": "AuthBarn.config.USERDATA_FILE",
    "اوث_بارن_اوث_بارن_LOG_DIR": "AuthBarn.AuthBarn.LOG_DIR",
    "اوث_بارن_اوث_بارن_USERS_LOG_FILE": "AuthBarn.AuthBarn.USERS_LOG_FILE",
    "اوث_بارن_اوث_بارن_بيرميسيون_FILE": "AuthBarn.AuthBarn.PERMISSION_FILE",
    "اوث_بارن_اوث_بارن_جينيرال_INFO_FILE": "AuthBarn.AuthBarn.GENERAL_INFO_FILE",
    "اوث_بارن_اوث_بارن_وسيرداتا_DIR": "AuthBarn.AuthBarn.USERDATA_DIR",
    "اوث_بارن_اوث_بارن_وسيرداتا_FILE": "AuthBarn.AuthBarn.USERDATA_FILE",
    "اوث_بارن_بيرميسيون_FILE": "AuthBarn.PERMISSION_FILE",
    "اوث_بارن_جينيرال_INFO_FILE": "AuthBarn.GENERAL_INFO_FILE",
    "اوث_بارن_لوجير_LOG_فورمات": "AuthBarn.logger.LOG_FORMAT",
    "اوث_بارن_لوجير_USERS_LOG_FILE": "AuthBarn.logger.USERS_LOG_FILE",
    "اوث_بارن_لوجير_جينيرال_INFO_FILE": "AuthBarn.logger.GENERAL_INFO_FILE",
    "اوث_بارن_وسيرداتا_DIR": "AuthBarn.USERDATA_DIR",
    "اوث_بارن_وسيرداتا_FILE": "AuthBarn.USERDATA_FILE",
}

IMPORT_MODULES = ['AuthBarn', 'AuthBarn.AuthBarn', 'AuthBarn.config', 'AuthBarn.logger']
IMPORT_CHECK = r"(?<![\w.])(?:AuthBarn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTHBARN_HELP = [
    "# authbarn - مكتبة AuthBarn للغة APL",
]

_AUTHBARN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _authbarn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTHBARN_CONSTS:
        return AUTHBARN_CONSTS[word]
    if word in AUTHBARN_FUNCS:
        return AUTHBARN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTHBARN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTHBARN_TOKEN.sub(_authbarn_replace, text)

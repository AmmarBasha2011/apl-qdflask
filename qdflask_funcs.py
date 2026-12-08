"""مولّد تلقائياً — مكتبة qdflask لـ APL.

مكتبة qdflask للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qdflask، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QDFLASK_FUNCS = {
    "قدفلاسك_إنشاء_ادمين_وسير": "qdflask.create_admin_user",
    "قدفلاسك_اوث_أضف_وسير": "qdflask.auth.add_user",
    "قدفلاسك_اوث_احذف_وسير": "qdflask.auth.delete_user",
    "قدفلاسك_اوث_قائمة_وسيرس": "qdflask.auth.list_users",
    "قدفلاسك_اوث_لوجاوت": "qdflask.auth.logout",
    "قدفلاسك_اوث_لوجين": "qdflask.auth.login",
    "قدفلاسك_اوث_يديت_وسير": "qdflask.auth.edit_user",
    "قدفلاسك_حمّل_وسير": "qdflask.load_user",
    "قدفلاسك_ريكوير_رول": "qdflask.require_role",
    "قدفلاسك_كلي_إنشاء_وسير": "qdflask.cli.create_user",
    "قدفلاسك_كلي_قائمة_وسيرس": "qdflask.cli.list_users",
    "قدفلاسك_كلي_ينيت_دب": "qdflask.cli.init_db",
    "قدفلاسك_موديلس_وسير": "qdflask.models.User",
    "قدفلاسك_موديلس_وسير_تشيك_باسورد": "qdflask.models.User.check_password",
    "قدفلاسك_موديلس_وسير_جلب": "qdflask.models.User.get",
    "قدفلاسك_موديلس_وسير_جلب_حسب_وسيرنام": "qdflask.models.User.get_by_username",
    "قدفلاسك_موديلس_وسير_جلب_حسب_يميل": "qdflask.models.User.get_by_email",
    "قدفلاسك_موديلس_وسير_جلب_فيريفيد_ادمينس": "qdflask.models.User.get_verified_admins",
    "قدفلاسك_موديلس_وسير_جلب_كل": "qdflask.models.User.get_all",
    "قدفلاسك_موديلس_وسير_جلب_كل_اكتيف": "qdflask.models.User.get_all_active",
    "قدفلاسك_موديلس_وسير_حدّث_آخر_لوجين": "qdflask.models.User.update_last_login",
    "قدفلاسك_موديلس_وسير_ضبط_باسورد": "qdflask.models.User.set_password",
    "قدفلاسك_موديلس_وسير_فاليدات_يميل": "qdflask.models.User.validate_email",
    "قدفلاسك_موديلس_وسير_هل_ادمين": "qdflask.models.User.is_admin",
    "قدفلاسك_موديلس_وسير_هل_ريدير": "qdflask.models.User.is_reader",
    "قدفلاسك_موديلس_وسير_هل_يديتور": "qdflask.models.User.is_editor",
    "قدفلاسك_موديلس_وسير_يملك_رول": "qdflask.models.User.has_role",
    "قدفلاسك_ميل_وتيلس_جلب_فيريفيد_ادمين_يميلس": "qdflask.mail_utils.get_verified_admin_emails",
    "قدفلاسك_ميل_وتيلس_سيند_إلى_ادمينس": "qdflask.mail_utils.send_to_admins",
    "قدفلاسك_ميل_وتيلس_سيند_يميل": "qdflask.mail_utils.send_email",
    "قدفلاسك_ميل_وتيلس_ينيت_ميل": "qdflask.mail_utils.init_mail",
    "قدفلاسك_ينيت_اوث": "qdflask.init_auth",
}

QDFLASK_CONSTS = {
}

IMPORT_MODULES = ['qdflask', 'qdflask.auth', 'qdflask.cli', 'qdflask.mail_utils', 'qdflask.models']
IMPORT_CHECK = r"(?<![\w.])(?:qdflask)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QDFLASK_HELP = [
    "# qdflask - مكتبة qdflask للغة APL",
]

_QDFLASK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qdflask_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QDFLASK_CONSTS:
        return QDFLASK_CONSTS[word]
    if word in QDFLASK_FUNCS:
        return QDFLASK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QDFLASK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QDFLASK_TOKEN.sub(_qdflask_replace, text)

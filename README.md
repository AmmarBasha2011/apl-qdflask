Last updated: 2026-12-08

# مكتبة qdflask للغة APL

مكتبة qdflask للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qdflask`.

## التثبيت

```
عمار مكتبة تحميل qdflask
```

أو من داخل مشروعك:

```apl
استورد qdflask
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qdflask`، فلازم تكون متسطبة:

```
pip install qdflask
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `قدفلاسك_إنشاء_ادمين_وسير` | `qdflask.create_admin_user` | دالة |
| `قدفلاسك_اوث_أضف_وسير` | `qdflask.auth.add_user` | دالة |
| `قدفلاسك_اوث_احذف_وسير` | `qdflask.auth.delete_user` | دالة |
| `قدفلاسك_اوث_قائمة_وسيرس` | `qdflask.auth.list_users` | دالة |
| `قدفلاسك_اوث_لوجاوت` | `qdflask.auth.logout` | دالة |
| `قدفلاسك_اوث_لوجين` | `qdflask.auth.login` | دالة |
| `قدفلاسك_اوث_يديت_وسير` | `qdflask.auth.edit_user` | دالة |
| `قدفلاسك_حمّل_وسير` | `qdflask.load_user` | دالة |
| `قدفلاسك_ريكوير_رول` | `qdflask.require_role` | دالة |
| `قدفلاسك_كلي_إنشاء_وسير` | `qdflask.cli.create_user` | دالة |
| `قدفلاسك_كلي_قائمة_وسيرس` | `qdflask.cli.list_users` | دالة |
| `قدفلاسك_كلي_ينيت_دب` | `qdflask.cli.init_db` | دالة |
| `قدفلاسك_موديلس_وسير` | `qdflask.models.User` | دالة |
| `قدفلاسك_موديلس_وسير_تشيك_باسورد` | `qdflask.models.User.check_password` | دالة |
| `قدفلاسك_موديلس_وسير_جلب` | `qdflask.models.User.get` | دالة |
| `قدفلاسك_موديلس_وسير_جلب_حسب_وسيرنام` | `qdflask.models.User.get_by_username` | دالة |
| `قدفلاسك_موديلس_وسير_جلب_حسب_يميل` | `qdflask.models.User.get_by_email` | دالة |
| `قدفلاسك_موديلس_وسير_جلب_فيريفيد_ادمينس` | `qdflask.models.User.get_verified_admins` | دالة |
| `قدفلاسك_موديلس_وسير_جلب_كل` | `qdflask.models.User.get_all` | دالة |
| `قدفلاسك_موديلس_وسير_جلب_كل_اكتيف` | `qdflask.models.User.get_all_active` | دالة |
| `قدفلاسك_موديلس_وسير_حدّث_آخر_لوجين` | `qdflask.models.User.update_last_login` | دالة |
| `قدفلاسك_موديلس_وسير_ضبط_باسورد` | `qdflask.models.User.set_password` | دالة |
| `قدفلاسك_موديلس_وسير_فاليدات_يميل` | `qdflask.models.User.validate_email` | دالة |
| `قدفلاسك_موديلس_وسير_هل_ادمين` | `qdflask.models.User.is_admin` | دالة |
| `قدفلاسك_موديلس_وسير_هل_ريدير` | `qdflask.models.User.is_reader` | دالة |
| `قدفلاسك_موديلس_وسير_هل_يديتور` | `qdflask.models.User.is_editor` | دالة |
| `قدفلاسك_موديلس_وسير_يملك_رول` | `qdflask.models.User.has_role` | دالة |
| `قدفلاسك_ميل_وتيلس_جلب_فيريفيد_ادمين_يميلس` | `qdflask.mail_utils.get_verified_admin_emails` | دالة |
| `قدفلاسك_ميل_وتيلس_سيند_إلى_ادمينس` | `qdflask.mail_utils.send_to_admins` | دالة |
| `قدفلاسك_ميل_وتيلس_سيند_يميل` | `qdflask.mail_utils.send_email` | دالة |
| `قدفلاسك_ميل_وتيلس_ينيت_ميل` | `qdflask.mail_utils.init_mail` | دالة |
| `قدفلاسك_ينيت_اوث` | `qdflask.init_auth` | دالة |

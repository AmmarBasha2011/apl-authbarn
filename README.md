Last updated: 2026-12-08

# مكتبة authbarn للغة APL

مكتبة AuthBarn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `AuthBarn`.

## التثبيت

```
عمار مكتبة تحميل authbarn
```

أو من داخل مشروعك:

```apl
استورد AuthBarn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `AuthBarn`، فلازم تكون متسطبة:

```
pip install AuthBarn
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 30، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوث_بارن_إعداد_اكتب_كريدينتيالس_إلى_ينف` | `AuthBarn.config.write_credentials_to_env` | دالة |
| `اوث_بارن_إعداد_جلب_كريدينتيالس_فروم_ينف` | `AuthBarn.config.get_credentials_from_env` | دالة |
| `اوث_بارن_إعداد_سيتوب_دب_1` | `AuthBarn.config.setup_db1` | دالة |
| `اوث_بارن_إعداد_كونيكت_دب` | `AuthBarn.config.connect_db` | دالة |
| `اوث_بارن_إعداد_ينسور_جسون_يكسيستس` | `AuthBarn.config.ensure_json_exists` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون` | `AuthBarn.AuthBarn.Action` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_أضف_بولك_وسير` | `AuthBarn.AuthBarn.Action.add_bulk_user` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_أضف_رول` | `AuthBarn.AuthBarn.Action.add_role` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_أضف_وسير` | `AuthBarn.AuthBarn.Action.add_user` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_احذف_رول` | `AuthBarn.AuthBarn.Action.remove_role` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_احذف_وسير` | `AuthBarn.AuthBarn.Action.remove_user` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_ريكوير_بيرميسيون` | `AuthBarn.AuthBarn.Action.require_permission` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_ساف_جسون` | `AuthBarn.AuthBarn.Action.save_json` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_عرض_وسير_معلومات` | `AuthBarn.AuthBarn.Action.view_user_info` | دالة |
| `اوث_بارن_اوث_بارن_اكتيون_فيريفيبيرميسيونس` | `AuthBarn.AuthBarn.Action.verifypermissions` | دالة |
| `اوث_بارن_اوث_بارن_الريدي_يكسيست` | `AuthBarn.AuthBarn.AlreadyExist` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون` | `AuthBarn.AuthBarn.Authentication` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_جينيرات_توكين` | `AuthBarn.AuthBarn.Authentication.generate_token` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_ريجيستير` | `AuthBarn.AuthBarn.Authentication.register` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_ريسيت_باسورد` | `AuthBarn.AuthBarn.Authentication.reset_password` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_سجل` | `AuthBarn.AuthBarn.Authentication.log` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_فيريفي_باسورد` | `AuthBarn.AuthBarn.Authentication.verify_password` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_لوجين` | `AuthBarn.AuthBarn.Authentication.login` | دالة |
| `اوث_بارن_اوث_بارن_اوثينتيكاتيون_هاشيد_باسورد` | `AuthBarn.AuthBarn.Authentication.hashed_password` | دالة |
| `اوث_بارن_اوث_بارن_بيرميسيون_دينيد` | `AuthBarn.AuthBarn.PermissionDenied` | دالة |
| `اوث_بارن_اوث_بارن_حمّل_جسون` | `AuthBarn.AuthBarn.load_json` | دالة |
| `اوث_بارن_اوث_بارن_نوت_فاوند` | `AuthBarn.AuthBarn.NotFound` | دالة |
| `اوث_بارن_اوث_بارن_وسيرنام_نوت_فاوند` | `AuthBarn.AuthBarn.UsernameNotFound` | دالة |
| `اوث_بارن_اوث_بارن_ونديفينيد` | `AuthBarn.AuthBarn.Undefined` | دالة |
| `اوث_بارن_اوث_بارن_ينكوريكت_باسورد` | `AuthBarn.AuthBarn.IncorrectPassword` | دالة |
| `اوث_بارن_LOG_DIR` | `AuthBarn.LOG_DIR` | ثابت |
| `اوث_بارن_USERS_LOG_FILE` | `AuthBarn.USERS_LOG_FILE` | ثابت |
| `اوث_بارن_إعداد_LOG_DIR` | `AuthBarn.config.LOG_DIR` | ثابت |
| `اوث_بارن_إعداد_USERS_LOG_FILE` | `AuthBarn.config.USERS_LOG_FILE` | ثابت |
| `اوث_بارن_إعداد_بيرميسيون_FILE` | `AuthBarn.config.PERMISSION_FILE` | ثابت |
| `اوث_بارن_إعداد_جينيرال_INFO_FILE` | `AuthBarn.config.GENERAL_INFO_FILE` | ثابت |
| `اوث_بارن_إعداد_وسيرداتا_DIR` | `AuthBarn.config.USERDATA_DIR` | ثابت |
| `اوث_بارن_إعداد_وسيرداتا_FILE` | `AuthBarn.config.USERDATA_FILE` | ثابت |
| `اوث_بارن_اوث_بارن_LOG_DIR` | `AuthBarn.AuthBarn.LOG_DIR` | ثابت |
| `اوث_بارن_اوث_بارن_USERS_LOG_FILE` | `AuthBarn.AuthBarn.USERS_LOG_FILE` | ثابت |
| `اوث_بارن_اوث_بارن_بيرميسيون_FILE` | `AuthBarn.AuthBarn.PERMISSION_FILE` | ثابت |
| `اوث_بارن_اوث_بارن_جينيرال_INFO_FILE` | `AuthBarn.AuthBarn.GENERAL_INFO_FILE` | ثابت |
| `اوث_بارن_اوث_بارن_وسيرداتا_DIR` | `AuthBarn.AuthBarn.USERDATA_DIR` | ثابت |
| `اوث_بارن_اوث_بارن_وسيرداتا_FILE` | `AuthBarn.AuthBarn.USERDATA_FILE` | ثابت |
| `اوث_بارن_بيرميسيون_FILE` | `AuthBarn.PERMISSION_FILE` | ثابت |
| `اوث_بارن_جينيرال_INFO_FILE` | `AuthBarn.GENERAL_INFO_FILE` | ثابت |
| `اوث_بارن_لوجير_LOG_فورمات` | `AuthBarn.logger.LOG_FORMAT` | ثابت |
| `اوث_بارن_لوجير_USERS_LOG_FILE` | `AuthBarn.logger.USERS_LOG_FILE` | ثابت |
| `اوث_بارن_لوجير_جينيرال_INFO_FILE` | `AuthBarn.logger.GENERAL_INFO_FILE` | ثابت |
| `اوث_بارن_وسيرداتا_DIR` | `AuthBarn.USERDATA_DIR` | ثابت |
| `اوث_بارن_وسيرداتا_FILE` | `AuthBarn.USERDATA_FILE` | ثابت |

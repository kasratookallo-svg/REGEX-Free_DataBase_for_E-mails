import sqlite3


def init_db():
    """
    اتصال به دیتابیس SQLite و ایجاد جدول users در صورت عدم وجود.
    """
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS users
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY
                       AUTOINCREMENT,
                       username
                       TEXT
                       UNIQUE,
                       password
                       TEXT
                   )
                   """)
    conn.commit()
    return conn, cursor


def validate_email(email: str) -> bool:
    """
    اعتبارسنجی ایمیل بر اساس قوانین:
    - دقیقاً یک '@'
    - حداقل یک کاراکتر قبل از '@'
    - وجود '.' بعد از '@'
    - عدم وجود '.' بلافاصله بعد از '@'
    - عدم وجود '.' در انتهای ایمیل
    """
    if email.count('@') != 1:
        return False
    local, domain = email.split('@')
    if not local:
        return False
    if '.' not in domain:
        return False
    if domain.startswith('.'):
        return False
    if domain.endswith('.'):
        return False
    return True


def validate_password(password: str) -> bool:
    """
    اعتبارسنجی رمز عبور بر اساس قوانین:
    - طول >= 6
    - حداقل یک عدد
    - حداقل یک حرف انگلیسی
    """
    if len(password) < 6:
        return False
    has_digit = any(ch.isdigit() for ch in password)
    has_alpha = any(ch.isalpha() for ch in password)
    return has_digit and has_alpha


def register_user(conn, cursor, username: str, password: str) -> bool:
    """
    تلاش برای ثبت کاربر جدید در دیتابیس.
    در صورت تکراری بودن ایمیل، False برمی‌گرداند.
    در صورت موفقیت، True برمی‌گرداند.
    """
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        print("\nاین ایمیل قبلاً ثبت شده است!")
        return False


if __name__ == "__main__":
    conn, cursor = init_db()

    while True:
        email = input("\nلطفاً ایمیل خود را وارد کنید:").strip()
        if not validate_email(email):
            print("\n⚠️ ایمیل نامعتبر! لطفاً ایمیل صحیح وارد کنید (مثال: example@domain.com)\n\n\n")
            continue

        password = input("\nلطفاً رمز عبور را وارد کنید:").strip()
        if not validate_password(password):
            print("\n⚠️ رمز عبور باید حداقل 6 کاراکتر و شامل عدد و حرف باشد!\n\n\n")
            continue

        if register_user(conn, cursor, email, password):
            print("\n✅ ثبت‌نام با موفقیت انجام شد!")
            break
'''
شرح مسئله:

برنامه‌ای بنویسید که اطلاعات کاربران را دریافت کرده و در یک پایگاه داده ذخیره کند.

مراحل کار:

1.  ایجاد پایگاه داده و جدول:

از پایگاه داده 
SQLite 
با نام 
`users.db`
 استفاده کنید. (میتوانید پایگاه داده دیگری هم استفاده کنید)
یک جدول به نام 
`users`
 ایجاد کنید که دارای سه ستون باشد:
`id` (کلید اصلی، عدد صحیح، افزایش خودکار)
`username` (رشته، منحصر به فرد)
`password` (رشته)


2.  دریافت و اعتبارسنجی ایمیل (نام کاربری):

برنامه باید یک **آدرس ایمیل** از کاربر دریافت کند.
اعتبارسنجی بدون استفاده از ماژول 
`re` (رجکس)
ایمیل باید حتماً شامل یک کاراکتر `@` باشد.
بعد از `@` باید حداقل یک نقطه (`.`) وجود داشته باشد.
نقطه (`.`) نباید بلافاصله بعد از `@` باشد (مثال: `a@.com` نادرست است).
نقطه (`.`) نباید در انتهای ایمیل باشد.
قبل از `@` باید حداقل یک کاراکتر وجود داشته باشد.
در صورت غیرمعتبر بودن ایمیل، پیام خطای مناسبی نمایش داده و دوباره از کاربر ورودی دریافت شود.

3.  دریافت و اعتبارسنجی رمز عبور:

برنامه باید یک رمز عبور از کاربر دریافت کند.
رمز عبور باید:
حداقل 6 کاراکتر طول داشته باشد.
شامل حداقل یک عدد باشد.
شامل حداقل یک حرف (الفبای انگلیسی) باشد.
در صورت غیرمعتبر بودن رمز، پیام خطا نمایش داده و دوباره ورودی دریافت شود.


4.  ذخیره‌سازی در پایگاه داده:

پس از معتبر بودن هر دو ورودی، اطلاعات کاربر 
(`username`ایمیل به عنوان) 
و رمز عبور
 در جدول
`users`
ذخیره شود.
در صورت موفقیت، پیام `ثبت‌نام با موفقیت انجام شد!` چاپ شود.


5.  مدیریت خطاهای احتمالی:

اگر ایمیل تکراری بود (از قبل در پایگاه داده وجود داشت)، پیام `"این ایمیل قبلاً ثبت شده است!"` نمایش داده و دوباره ایمیل جدید دریافت شود.

'''
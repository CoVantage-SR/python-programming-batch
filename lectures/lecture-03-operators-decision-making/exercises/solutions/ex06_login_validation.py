# ==============================================================================
# Solution — Exercise 06: Login System Validation
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

correct_username = "admin"
# اسم المستخدم الصحيح المسجل بالنظام

correct_password = "python123"
# كلمة السر الصحيحة المسجلة بالنظام

entered_username = input("Enter username: ")
# إدخال اسم المستخدم من الشاشة

entered_password = input("Enter password: ")
# إدخال كلمة السر من الشاشة

if entered_username == correct_username and entered_password == correct_password:
    # المقارنة الشرطية المزدوجة باستخدام and للتحقق من الاثنين معاً
    print("Login Successful! Welcome Admin.")
    # رسالة نجاح تسجيل الدخول

else:
    # في حالة خطأ أحدهما أو كلاهما
    print("Invalid Username or Password!")
    # رسالة فشل الدخول

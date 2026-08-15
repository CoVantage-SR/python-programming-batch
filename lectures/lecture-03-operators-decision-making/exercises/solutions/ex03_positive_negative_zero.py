# ==============================================================================
# Solution — Exercise 03: Positive / Negative / Zero Checker
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

num = float(input("Enter any number: "))
# قراءة الرقم كـ float من المستخدم

if num > 0:
    # التحقق هل الرقم أكبر من صفر
    print(f"The number {num} is Positive (موجب).")
    # طباعة رقم موجب

elif num < 0:
    # التحقق هل الرقم أصغر من صفر
    print(f"The number {num} is Negative (سالب).")
    # طباعة رقم سالب

else:
    # القيمة المتبقية هي الصفر
    print("The number is Zero (صفر).")
    # طباعة الرقم صفر

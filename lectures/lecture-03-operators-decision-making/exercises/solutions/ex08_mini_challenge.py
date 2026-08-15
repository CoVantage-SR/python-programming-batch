# ==============================================================================
# Solution — Exercise 08: Mini Challenge: Amusement Park Gate
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

vip_input = input("Do you have a VIP Pass? (yes / no): ").strip().lower()
# قراءة حالة تذكرة الـ VIP وتحويلها لحروف صغيرة

has_vip = vip_input == "yes"
# تحويل الإجابة إلى قيمة منطقية True أو False

if has_vip:
    # الشرط الأول: إذا كان لديه VIP يدخل مباشرة
    print("VIP Pass Detected: Access Granted! Welcome to the ride.")
    # السماح بالدخول الفوري لأعضاء VIP

else:
    # ليس لديه VIP: يتم تطبيق شروط السن والطول
    age = int(input("Enter your age: "))
    # قراءة العمر

    height = float(input("Enter your height in cm: "))
    # قراءة الطول بالسنتيمتر

    if age >= 12 and height >= 140.0:
        # التحقق من أن العمر 12 فأكثر والطول 140 سم فأكثر
        print("Standard Pass Accepted: Access Granted! Enjoy the ride.")
        # السماح بالدخول لاستيفاء الشروط

    elif age < 12 and height < 140.0:
        # عدم استيفاء كلا الشرطين
        print("Access Denied: You are below age and height requirements.")
        # رفض الدخول لعدم استيفاء السن والطول

    elif age < 12:
        # عدم استيفاء السن فقط
        print("Access Denied: You must be at least 12 years old.")
        # رفض الدخول بسبب السن

    else:
        # عدم استيفاء الطول فقط
        print("Access Denied: You must be at least 140 cm tall.")
        # رفض الدخول بسبب الطول

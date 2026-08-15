# ==============================================================================
# Lecture 03 — Operators & Decision Making
# Example 08: Nested Conditions — الشروط المتداخلة
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. نظام التحقق من الدخول باستخدام Nested if (شروط داخل شروط)
# ------------------------------------------------------------------------------
age = 20
# تخزين عمر المستخدم 20

has_id = True
# تحديد أن المستخدم لديه بطاقة هوية شخصية

is_ticket_valid = False
# تحديد أن التذكرة منتهية الصلاحية أو غير صالحة

print("=== Nested Conditions Gate System ===")
# طباعة عنوان النظام

if age >= 18:
    # الشرط الأول (الخارجي): التأكد من السن القانوني أولاً
    print("Step 1 Passed: Age requirement met.")
    # اجتياز المرحلة الأولى الخاصة بالعمر

    if has_id:
        # الشرط الثاني (الداخلي الأول): يتم التحقق منه فقط لو نجح شرط العمر
        print("Step 2 Passed: ID verified.")
        # اجتياز مرحلة التحقق من الهوية

        if is_ticket_valid:
            # الشرط الثالث (الداخلي الأكثر عمقاً): التحقق من التذكرة
            print("Access Granted: Welcome to the event!")
            # السماح بالدخول عند نجاح كافة الشروط المتداخلة

        else:
            # في حالة فشل شرط التذكرة رغم نجاح العمر والهوية
            print("Access Denied: Ticket is invalid or expired.")
            # رفض الدخول بسبب التذكرة

    else:
        # في حالة فشل شرط الهوية رغم نجاح شرط العمر
        print("Access Denied: You must present a valid ID card.")
        # رفض الدخول بسبب عدم إبراز الهوية

else:
    # في حالة فشل الشرط الخارجي الأول (العمر أقل من 18)
    print("Access Denied: You are under 18 years old.")
    # رفض الدخول بسبب السن


# ------------------------------------------------------------------------------
# 2. المقارنة بين Nested if والمعامل المنطقي and
# ------------------------------------------------------------------------------
print("\n=== Equivalent logic using logical AND ===")
# طباعة ترويسة توضيح البديل باستخدام and

if age >= 18 and has_id and is_ticket_valid:
    # جميع الشروط في سطر واحد باستخدام and
    print("Access Granted!")
    # السماح بالدخول

else:
    # لا نستطيع معرفة أي شرط بالضبط هو الذي فشل بسهولة مقارنة بالـ Nested
    print("Access Denied: One or more requirements failed.")
    # رفض الدخول مع رسالة عامة

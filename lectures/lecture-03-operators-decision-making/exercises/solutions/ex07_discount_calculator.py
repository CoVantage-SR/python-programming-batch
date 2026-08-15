# ==============================================================================
# Solution — Exercise 07: Store Discount Calculator
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

bill_amount = float(input("Enter total bill amount: "))
# قراءة قيمة الفاتورة كـ float

if bill_amount >= 100.0:
    # فحص هل الفاتورة 100 أو أكثر للحصول على الخصم
    discount_percentage = 0.10
    # نسبة الخصم 10%

    discount_amount = bill_amount * discount_percentage
    # حساب قيمة الخصم

else:
    # الفاتورة أقل من 100
    discount_percentage = 0.0
    # لا يوجد خصم

    discount_amount = 0.0
    # قيمة الخصم صفر

final_total = bill_amount - discount_amount
# حساب الصافي بعد الخصم

print("\n--- Receipt Summary ---")
# طباعة عنوان الفاتورة

print(f"Original Bill : ${bill_amount:.2f}")
# طباعة المبلغ الأصلي

print(f"Discount ({discount_percentage * 100:.0f}%): ${discount_amount:.2f}")
# طباعة مبلغ الخصم

print(f"Final Total   : ${final_total:.2f}")
# طباعة المبلغ الصافي النهائي

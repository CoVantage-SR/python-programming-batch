# ==============================================================================
# Solution — Exercise 05: Student Grade Evaluation
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

score = float(input("Enter exam score (0 - 100): "))
# قراءة الدرجة كـ float

if score < 0 or score > 100:
    # التحقق من أن الدرجة صحيحة ضمن النطاق
    print("Invalid Score! Must be between 0 and 100.")
    # رسالة خطأ النطاق

elif score >= 90:
    # الدرجة 90 فأكثر
    print("Grade: A")
    # تقدير ممتاز

elif score >= 80:
    # الدرجة 80 فأكثر
    print("Grade: B")
    # تقدير جيد جداً

elif score >= 70:
    # الدرجة 70 فأكثر
    print("Grade: C")
    # تقدير جيد

elif score >= 50:
    # الدرجة 50 فأكثر
    print("Grade: D")
    # تقدير مقبول

else:
    # الدرجة أقل من 50
    print("Grade: F (Fail)")
    # تقدير راسب

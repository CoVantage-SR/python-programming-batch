# ==============================================================================
# Lecture 02 — Python Fundamentals
# Example 06: Type Conversion — تحويل أنواع البيانات (Casting)
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# 1. تحويل نص يحتوي على رقم إلى عدد صحيح (str -> int)
age_str = input("Enter your age: ")
# قراءة العمر كنص من المستخدم

age_num = int(age_str)
# تحويل النص المدخل إلى عدد صحيح int لاستخدامه في الحسابات

next_year_age = age_num + 1
# إجراء عملية جمع حسابية صحيحة بعد تحويل النوع

print("Next year you will be:", next_year_age)
# طباعة العمر القادم بعد إتمام الحسابات

# 2. الاختصار الشائع: التحويل المباشر مع القراءة
birth_year = int(input("Enter your birth year: "))
# قراءة السنة وتحويلها فوراً إلى int في سطر برمجي واحد

calculated_age = 2026 - birth_year
# حساب العمر عبر طرح سنة الميلاد من السنة الحالية 2026

print("Your calculated age is:", calculated_age)
# طباعة العمر المحسوب بنجاح

# 3. التحويل إلى عدد عشري (str -> float)
gpa_input = input("Enter your GPA (e.g. 3.75): ")
# قراءة المعدل التراكمي كنص من المستخدم

gpa_float = float(gpa_input)
# تحويل النص إلى عدد عشري float لدعم العلامة العشرية

print("GPA after 0.1 bonus:", gpa_float + 0.1)
# إضافة إضافة 0.1 على المعدل العشري وطباعته

# 4. تحويل رقم إلى نص (int/float -> str)
points = 250
# تعيين متغير النقاط بأرقام صحيحة

message = "Total earned points: " + str(points)
# تحويل العدد الصحيح إلى نص str للتمكن من ربطه مع نص آخر

print(message)
# طباعة الرسالة النصية المدمجة

# 5. التحويل إلى قيمة منطقية (bool conversion)
print("bool(0):", bool(0))
# الرقم 0 يتحول دائماً إلى القيمة المنطقية False

print("bool(100):", bool(100))
# أي رقم غير الصفر يتحول دائماً إلى القيمة المنطقية True

print("bool(''):", bool(""))
# النص الفارغ "" يتحول إلى القيمة المنطقية False

print("bool('Ibrahim'):", bool("Ibrahim"))
# النص الذي يحتوي على حروف يتحول إلى القيمة المنطقية True

# ==============================================================================
# Lecture 02 — Python Fundamentals
# Mini Project: Student Information System (نظام معلومات الطالب)
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# طباعة عنوان النظام والترويسة
print("=" * 50)
# طباعة 50 علامة = كسطر جمالي بداية الترويسة

print("      STUDENT INFORMATION SYSTEM — LECTURE 02      ")
# طباعة عنوان المشروع في منتصف الشاشة

print("=" * 50)
# طباعة سطر فاصل لإغلاق الترويسة

# 1. جمع البيانات من المستخدم القادم من اللوحة
student_name = input("Enter Student Full Name: ")
# قراءة الاسم الكامل للطالب كنص

raw_age = input("Enter Student Age: ")
# قراءة عمر الطالب كنص من المستخدم

student_city = input("Enter Student City: ")
# قراءة اسم مدينة الإقامة للطالب

course_title = input("Enter Enrolled Course Title: ")
# قراءة اسم الكورس الملتحق به الطالب

raw_score = input("Enter Exam Score (0 to 100): ")
# قراءة درجة الامتحان المدخلة من المستخدم

# 2. معالجة وتدقيق أنواع البيانات (Type Conversion & Processing)
student_age = int(raw_age)
# تحويل عمر الطالب إلى عدد صحيح int لإمكانية معالجته ريادياً

student_score = float(raw_score)
# تحويل درجة الامتحان إلى عدد عشري float لدعم الكسور

# 3. حسابات وتقييم بسيط للمخرجات
birth_year_estimate = 2026 - student_age
# تقدير سنة ميلاد الطالب عبر طرح عمره من السنة الحالية 2026

# 4. عرض التقرير النهائي المنسق (Formatted Summary Report)
print("\n" + "=" * 50)
# طباعة سطر جديد مع فاصل مكوّن من 50 علامة = للتقرير

print("               OFFICIAL STUDENT REPORT            ")
# طباعة عنوان التقرير النهائي

print("=" * 50)
# طباعة سطر فاصل تحت عنوان التقرير

print(f"Student Name : {student_name.upper()}")
# طباعة اسم الطالب بعد تحويل أحرفه إلى كبيرة upper()

print(f"Age          : {student_age} years old (Est. Birth Year: {birth_year_estimate})")
# طباعة العمر المجهز وسنة الميلاد التقديرية باستخدام f-string

print(f"City         : {student_city.strip().capitalize()}")
# طباعة المدينة بعد تنظيف المسافات وحصانة الحرف الأول كبيراً

print(f"Course       : {course_title}")
# طباعة اسم الدورة التدريبية

print(f"Exam Score   : {student_score:.1f} / 100.0")
# طباعة الدرجة بنسق عشري خانة واحدة بعد العلامة .1f

print("-" * 50)
# طباعة سطر فاصل متقطع بين البيانات والحالة

print(f"Data Status  : Verified (Record created successfully)")
# طباعة حالة تأكيد حفظ التقرير بالنظام

print("=" * 50)
# طباعة سطر فاصل نهائي لإغلاق التقرير

print("Thank you for using Student Information System!")
# طباعة رسالة شكر ختامية للمستخدم

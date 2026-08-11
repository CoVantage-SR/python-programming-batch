# ==============================================================================
# Lecture 02 — Python Fundamentals
# Example 04: Data Types & type() — أنواع البيانات والدالة type
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# 1. النوع النصي (String — str)
course_title = "Python Programming"
# تخزين نص يتكون من مجموعة من الحروف داخل المتغير course_title

print("Data:", course_title)
# طباعة المحتوى النصي للمتغير

print("Type:", type(course_title))
# استخدام الدالة type لمعرفة نوع البيانات النصية str

# 2. النوع العددي الصحيح (Integer — int)
student_count = 50
# تخزين عدد صحيح بدون أرقام عشرية داخل المتغير student_count

print("Data:", student_count)
# طباعة قيمة عدد الطلاب

print("Type:", type(student_count))
# طباعة نوع المتغير وهو int

# 3. النوع العددي العشري (Float — float)
student_gpa = 3.85
# تخزين عدد عشري يحتوي على علامة عشرية داخل student_gpa

print("Data:", student_gpa)
# طباعة قيمة المعدل التراكمي

print("Type:", type(student_gpa))
# طباعة نوع المتغير وهو float

# 4. النوع المنطقي (Boolean — bool)
is_enrolled = True
# تخزين قيمة منطقية صواب True للإشارة لتمكن الطالب من التسجيل

print("Data:", is_enrolled)
# طباعة الحالة المنطقية

print("Type:", type(is_enrolled))
# طباعة نوع المتغير وهو bool

# 5. نوع عدم وجود قيمة (NoneType — None)
certificate_id = None
# تخزين القيمة الخاصة None للإشارة إلى عدم صدور الشهادة بعد

print("Data:", certificate_id)
# طباعة قيمة عدم التعيين None

print("Type:", type(certificate_id))
# طباعة نوع المتغير وهو NoneType

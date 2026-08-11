# ==============================================================================
# Lecture 02 — Python Fundamentals
# Example 08: f-strings — تنسيق النصوص الحديث في بايثون
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# 1. المفهوم الأساسي لـ f-string
student_name = "Ibrahim"
# تخزين اسم الطالب

student_age = 20
# تخزين عمر الطالب

formatted_message = f"My name is {student_name} and I am {student_age} years old."
# دمج المتغيرات مباشرة داخل النص باستخدام f وقوسين مجعدين {}

print(formatted_message)
# طباعة النص المنسق بالكامل

# 2. تضمين العمليات الحسابية داخل f-string
price = 150
# سعر المنتج

tax = 20
# قيمة الضريبة

print(f"Total Amount: {price + tax} EGP")
# إجراء عملية الجمع الحسابية مباشرة داخل القوسين {} أثناء الطباعة

# 3. إظهار أنواع البيانات المتعددة في جملة واحدة منظمة
city = "Cairo"
# المدينة

gpa = 3.9
# المعدل التراكمي

is_graduated = False
# حالة التخرج

summary = f"Student {student_name} from {city} has GPA {gpa}. Graduated: {is_graduated}"
# دمج نصوص وأعداد صحيحة وعشرية وقيم منطقية في سطر واحد احترافي

print(summary)
# طباعة تقرير الملخص المنسق

# 4. تنسيق الأرقام العشرية (Floating Point Formatting)
pi_value = 3.14159265
# قيمة دقيقة للعدد باي

print(f"Formatted PI (2 decimals): {pi_value:.2f}")
# تقريب العدد العشري ليعرض رقمين فقط بعد العلامة العشرية باستخدام .2f

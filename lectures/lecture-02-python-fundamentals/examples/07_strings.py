# ==============================================================================
# Lecture 02 — Python Fundamentals
# Example 07: String Basics & Operations — أساسيات النصوص والعمليات عليها
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# 1. دمج النصوص (String Concatenation +)
first_name = "Ibrahim"
# تخزين الاسم الأول

last_name = "El Shishtawy"
# تخزين اسم العائلة

full_name = first_name + " " + last_name
# دمج الاسم الأول مع مسافة واسم العائلة للحصول على الاسم الكامل

print("Full Name:", full_name)
# طباعة الاسم الكامل المدمج

# 2. تكرار النصوص (String Repetition *)
separator_line = "=" * 30
# تكرار الرمز = 30 مرة لإنشاء سطر فاصل في المخرجات

print(separator_line)
# طباعة السطر الفاصل المكرر

# 3. التحقق من وجود كلمة داخل نص (Membership Operator: in)
course_description = "Master Python Programming from basics to software engineering"
# تخزين وصف الدورة في متغير نصي

has_python = "Python" in course_description
# التحقق مما إذا كانت كلمة Python موجودة داخل النص وتخزين النتيجة True/False

print("Contains 'Python'?:", has_python)
# طباعة نتيجة الفحص المنطقية

# 4. حساب طول النص (len function)
text_length = len(full_name)
# حساب عدد الحروف والمسافات داخل متغير full_name

print("Length of Full Name:", text_length)
# طباعة عدد أحرف الاسم الكامل

# 5. تحويل حالة الأحرف (upper & lower)
raw_code = "python"
# نص بحروف صغيرة

print("Upper:", raw_code.upper())
# تحويل جميع أحرف النص إلى حروف كبيرة UPPERCASE

print("Lower:", "WELCOME".lower())
# تحويل جميع أحرف النص إلى حروف صغيرة lowercase

# 6. تنظيف المسافات الزائدة (strip)
user_input_with_spaces = "   cairo_egypt   "
# نص يحتوي على مسافات زائدة في البداية والنهاية

cleaned_input = user_input_with_spaces.strip()
# مسح وحذف المسافات الفارغة من أطراف النص

print("Cleaned text:", cleaned_input)
# طباعة النص بعد التنظيف بدون مسافات جانبية

# 7. استبدال الأجزاء (replace)
original_text = "I like Java"
# نص يحتوي على كلمة Java

updated_text = original_text.replace("Java", "Python")
# استبدال كلمة Java بكلمة Python داخل النص

print("Replaced Text:", updated_text)
# طباعة النص المعدل بعد الاستبدال

# 8. تقسيم النص إلى قائمة كلمات (split)
programming_languages = "Python,Java,C++,JavaScript"
# نص يحتوي على أسماء لغات مفصولة بفاصلة

languages_list = programming_languages.split(",")
# تقسيم النص عند كل فاصلة وتحويله إلى قائمة كلمات

print("Languages List:", languages_list)
# طباعة القائمة المقطعة الناتج عن العمل

# 9. رموز الهروب الخاصة (Escape Characters: \n, \t, \\, \", \')
multiline_escape = "Line 1\nLine 2\tTabbed"
# استخدام n\ لسطر جديد و t\ لمسافة جدولة tab

print(multiline_escape)
# طباعة النص المنسق برموز الهروب

quoted_text = "He said: \"Python is awesome!\""
# استخدام \" لكتابة علامات تنصيص داخل النص بدون إنهاء القيمة

print(quoted_text)
# طباعة النص المحتوي على اقتباس

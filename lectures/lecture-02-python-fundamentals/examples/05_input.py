# ==============================================================================
# Lecture 02 — Python Fundamentals
# Example 05: User Input — الدالة input والقراءة من المستخدم
# Instructor: Ibrahim El Shishtawy
# ==============================================================================

# 1. قراءة اسم المستخدم كمدخل نصي
student_name = input("Enter your full name: ")
# الدالة input تعرض الرسالة للعميل وتنتظر كتابته ثم ترجع النتيجة كنص

print("Hello,", student_name)
# طباعة رسالة ترحيبية تحتوي على اسم الطالب المدخل

print("Type of student_name:", type(student_name))
# التأكيد على أن القيمة المدخلة عبر input دائماً تكون من النوع النصي str

# 2. قراءة رقم وإثبات أن input ترجعه كنص أولاً
raw_age_input = input("Enter your age: ")
# طلب إدخال عمر الطالب بواسطة المستخدم

print("Raw age value:", raw_age_input)
# طباعة القيمة التي كتبها المستخدم كما هي

print("Type of raw_age_input:", type(raw_age_input))
# الدالة type تبين أن العمر المخزن ما زال نصاً str رغم أنه أرقام!

# 3. إظهار المشكلة عند محاولة إجراء عمليات حسابية على النص القادم من input
# uncommitted_math = raw_age_input + 5
# السطر أعلاه سيتسبب في خطأ TypeError لأننا نحاول جمع نص مع رقم صحيح!
print("Note: input() ALWAYS returns a string! Type conversion is needed for math.")
# تذكير تنبيهي هام بأن input() دائماً ترجع نصاً ويجب تحويله قبل العمليات الحسابية

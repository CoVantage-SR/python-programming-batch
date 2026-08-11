# Lecture 02 — Python Fundamentals (أساسيات لغة بايثون)

**Course:** Python Programming Course  
**Instructor:** Ibrahim El Shishtawy  
**Target Level:** Beginners (المبتدئين)  

---

## 📌 جدول المحتويات (Table of Contents)
1. [مقدمة وهيكل لغة بايثون (Python Syntax & Source Code)](#1-مقدمة-وهيكل-لغة-بايثون-python-syntax--source-code)
2. [الأسماء المحجوزة والمعرفات (Keywords & Identifiers)](#2-الأسماء-المحجوزة-والمعرفات-keywords--identifiers)
3. [طباعة البيانات (The `print()` Function)](#3-طباعة-البيانات-the-print-function)
4. [التعليقات في الكود (Comments)](#4-التعليقات-في-الكود-comments)
5. [المتغيرات والثوابت (Variables & Constants)](#5-المتغيرات-والثوابت-variables--constants)
6. [أنواع البيانات والدالة `type()` (Data Types & `type()`)](#6-أنواع-البيانات-والدالة-type-data-types--type)
7. [استقبال البيانات من المستخدم (User Input & `input()`)](#7-استقبال-البيانات-من-المستخدم-user-input--input)
8. [تحويل أنواع البيانات (Type Conversion / Casting)](#8-تحويل-أنواع-البيانات-type-conversion--casting)
9. [التعامل مع النصوص (String Basics & Operations)](#9-التعامل-مع-النصوص-string-basics--operations)
10. [العمليات الحسابية والأعداد (Arithmetic Operations & Numbers)](#10-العمليات-الحسابية-والأعداد-arithmetic-operations--numbers)
11. [رموز الهروب (Escape Characters)](#11-رموز-الهروب-escape-characters)
12. [تنسيق النصوص الحديث (f-strings)](#12-تنسيق-النصوص-الحديث-f-strings)
13. [الملخص والأخطاء الشائعة (Cheat Sheet & Common Mistakes)](#13-الملخص-والأخطاء-الشائعة-cheat-sheet--common-mistakes)
14. [خريطة الطريق للمحاضرات القادمة (Roadmap Ahead)](#14-خريطة-الطريق-للمحاضرات-القادمة-roadmap-ahead)

---

## 1. مقدمة وهيكل لغة بايثون (Python Syntax & Source Code)

### Concept — المفهوم
* **Source Code — الكود المصدري:** هو مجموعة التعليمات والأوامر المكتوبة بلغة يفهمها الإنسان (مثل بايثون) ليقوم الكمبيوتر بتنفيذها.
* **Syntax — قواعد كتابة الكود:** هي القواعد اللغوية الصارمة التي تحكم كيفية كتابة الكود في بايثون. أي مخالفة لهذه القواعد تسبب خطأً يسمى `SyntaxError`.

### Explanation — الشرح
تتميز لغة بايثون بأنها لغة عالية المستوى (High-Level Language) وقريبة جدًا من اللغة الإنجليزية. كما تعتمد على **المسافات البادئة (Indentation)** لتنظيم الأسطر البرمجية بدلاً من الأقواس `{}` المستعملة في لغات أخرى.

---

## 2. الأسماء المحجوزة والمعرفات (Keywords & Identifiers)

### Concept — المفهوم
* **Identifier — المعرّف:** هو اسم يختاره المبرمج لتسمية متغير، دالة، أو فئة (Class).
* **Keyword — الكلمة المحجوزة:** هي كلمة مخصصة محجوزة داخل لغة بايثون ولها معنى محدد، ولا يمكن استخدامها كاسم متغير.

### Keywords in Python (أمثلة الكلمات المحجوزة)
تتضمن بايثون كلمات مثل: `False`, `True`, `None`, `and`, `as`, `assert`, `def`, `class`, `if`, `else`, `import`, `return`, `for`, `while`.

### Identifier Naming Rules (قواعد تسمية المعرفات)
1. يجب أن يبدأ بحرف إنجليزي (`a-z`, `A-Z`) أو فاصلة سفلية (`_`).
2. لا يمكن أن يبدأ برقم (`1name` خطأ ❌ / `name1` صحيح ✅).
3. يتكون فقط من أحرف، أرقام، وفواصل سفلية (`_`).
4. بايثون حساسة لحالة الأحرف (Case-Sensitive): `Age` تختلف عن `age`.
5. يفضل اتباع نمط **Snake Case** (كلمات بحروف صغيرة يفصل بينها `_` مثل `user_age`).

---

## 3. طباعة البيانات (The `print()` Function)

### Concept — المفهوم
الدالة `print()` تُستخدم لإخراج وتحضير البيانات وعرضها على الشاشة (Console / Terminal).

### Syntax — طريقة الكتابة
```python
print(value1, value2, ..., sep=' ', end='\n')
```

### Parameters — العوامل الأساسية
* `sep` (Separator): الفاصل بين العناصر المطبوعة (الافتراضي هو مسافة واحدة `" "`).
* `end` (End Character): المعامل الذي ينهي السطر بعد الطباعة (الافتراضي هو سطر جديد `\n`).

### Examples — أمثلة تطبيقة

#### مثال 1: طباعة قيم بسيطة
```python
print("Hello, World!")
# طباعة نص بسيط على الشاشة

print(100)
# طباعة عدد صحيح 100

print(3.14)
# طباعة عدد عشري 3.14
```
**Output — المخرجات:**
```text
Hello, World!
100
3.14
```

#### مثال 2: استخدام `sep` و `end`
```python
print("2026", "08", "11", sep="-")
# طباعة القيم مع استخدام الفاصل - بينها

print("Hello", end=" ")
# طباعة Hello وعدم الانتقال لسطر جديد مع إضافة مسافة في النهاية

print("World")
# طباعة World على نفس السطر السابق
```
**Output — المخرجات:**
```text
2026-08-11
Hello World
```

### Common Mistake — خطأ شائع
```python
# ❌ خطأ syntax: نساء علامات التنصيص حول النص
print(Hello)
# سبب الخطأ: بايثون تظن أن Hello اسم متغير غير موجود

# ✅ التصحيح
print("Hello")
# وضع النص بين علامات تنصيص
```

---

## 4. التعليقات في الكود (Comments)

### Concept — المفهوم
التعليق هو نص يكتبه المبرمج داخل الكود لتوضيح الشرح، ويتجاهله مفسر بايثون (Interpreter) تمامًا أثناء التشغيل.

### Types of Comments — أنواع التعليقات
1. **Single-line Comment — تعليق أحادي السطر:** يبدأ برمز `#`.
2. **Multi-line Comment / Docstring — تعليق متعدد الأسطر:** يوضع بين ثلاث علامات تنصيص `"""` أو `'''`.

### Example — مثال
```python
# تعيين قيمة المتغير age برقم صحيح
age = 20
# إنشاء متغير age وتخزين العدد 20 بداخله

"""
هذا تعليق يمتد على عدة أسطر
تستطيع استخدامه لتوضيح تفاصيل المشروع
"""
print(age)
# طباعة قيمة العمر على الشاشة
```

---

## 5. المتغيرات والثوابت (Variables & Constants)

### Concept — المفهوم
* **Variable — المتغير:** مكان محجوز في ذاكرة الكمبيوتر (RAM) لتخزين البيانات التي يمكن أن تتغير أثناء تشغيل البرنامج.
* **Assignment (`=`) — معامل التعيين:** الرمز الذي يقوم بنقل القيمة الموجودة على اليمين وتخزينها في المتغير على اليسار.
* **Constant — الثابت:** قيمة لا ينبغي تغييرها أثناء تشغيل البرنامج. في بايثون، نكتب أسماء الثوابت بحروف كبيرة (`UPPERCASE`) لتنبيه المبرمجين.

### Example — مثال
```python
student_name = "Ibrahim"
# إنشاء متغير باسم student_name وتخزين النص "Ibrahim" بداخله

student_age = 20
# تخزين الرقم 20 داخل المتغير student_age

student_age = 21
# إعادة تعيين وتحديث قيمة المتغير إلى 21

MAX_STUDENTS = 100
# كتابة اسم الثابت بحروف كبيرة بالكامل للإشارة إلى أن قيمته لا تتغير
```

---

## 6. أنواع البيانات والدالة `type()` (Data Types & `type()`)

### Primary Data Types — أنواع البيانات الأساسية

| Data Type | Name in Python | Description — الوصف | Example — مثال |
| :--- | :--- | :--- | :--- |
| **String** | `str` | نصوص ورموز محاطة بتنصيص | `"Cairo"`, `'123'` |
| **Integer** | `int` | أعداد صحيحة بدون كسور | `25`, `-10`, `0` |
| **Float** | `float` | أعداد عشرية تحتوي على علامة | `3.14`, `99.9` |
| **Boolean** | `bool` | قيم منطقية صواب أو خطأ | `True`, `False` |
| **NoneType**| `None` | قيمة تمثل عدم وجود بيانات | `None` |

### `type()` Function — الدالة `type()`
تُستخدم الدالة `type()` لمعرفة نوع البيانات الموجودة داخل متغير أو قيمة.

### Example — مثال
```python
name = "Ibrahim"
# تخزين نص في المتغير name

age = 20
# تخزين عدد صحيح في المتغير age

gpa = 3.8
# تخزين عدد عشري في المتغير gpa

is_active = True
# تخزين قيمة منطقية في المتغير is_active

print(type(name))
# معرفة نوع المتغير name والمخرجات <class 'str'>

print(type(age))
# معرفة نوع المتغير age والمخرجات <class 'int'>

print(type(gpa))
# معرفة نوع المتغير gpa والمخرجات <class 'float'>

print(type(is_active))
# معرفة نوع المتغير is_active والمخرجات <class 'bool'>
```

---

## 7. استقبال البيانات من المستخدم (User Input & `input()`)

### Concept — المفهوم
تُستخدم الدالة `input()` لتوقف تنفيذ البرنامج وانتظار إدخال البيانات من المستخدم عبر لوحة المفاتيح.

### 🚨 حقيقة مهمة جداً (Crucial Fact)
> **تُرجع الدالة `input()` دائماً القيمة كـ String (نص)، حتى لو أدخل المستخدم أرقاماً!**

### Example — مثال
```python
user_name = input("Enter your name: ")
# استقبال اسم المستخدم من اللوحة وتخزينه في user_name

print("Welcome,", user_name)
# طباعة الترحيب باسم المستخدم

user_age = input("Enter your age: ")
# استقبال عمر المستخدم، والقيمة المحفوظة تكون نوعها str

print(type(user_age))
# طباعة نوع المتغير للتأكد من أنه <class 'str'>
```

---

## 8. تحويل أنواع البيانات (Type Conversion / Casting)

### Concept — المفهوم
عملية تحويل قيمة من نوع بيانات إلى نوع آخر لمناسبتها للعمليات المطلوب إجراؤها.

### Casting Functions — دوال التحويل
* `int(x)`: تحويل القيمة `x` إلى عدد صحيح.
* `float(x)`: تحويل القيمة `x` إلى عدد عشري.
* `str(x)`: تحويل القيمة `x` إلى نص.
* `bool(x)`: تحويل القيمة `x` إلى قيمة منطقية (`0` والنص الفارغ `""` يعطيان `False` والاقي `True`).

### Examples — أمثلة
```python
# 1. تحويل المدخلات إلى int
age_input = input("Enter your age: ")
# قراءة العمر كنص

age = int(age_input)
# تحويل النص إلى رقم صحيح int

print("Age next year:", age + 1)
# إجراء عملية جمع حسابية بنجاح

# 2. التحويل المباشر في سطر واحد (طريقة احترافية)
gpa = float(input("Enter your GPA: "))
# قراءة التقدير وتحويله مباشرة إلى عدد عشري float

print("GPA:", gpa)
# طباعة قيمة المعدل العشري
```

---

## 9. التعامل مع النصوص (String Basics & Operations)

### String Operations — العمليات الأساسية على النصوص

| Operation / Method | Description — الوصف | Example Code | Result |
| :--- | :--- | :--- | :--- |
| `+` | **Concatenation — دمج النصوص** | `"Py" + "thon"` | `"Python"` |
| `*` | **Repetition — تكرار النص** | `"Hi" * 3` | `"HiHiHi"` |
| `in` | **Membership — التحقق من وجود كلمة** | `"Py" in "Python"` | `True` |
| `len()` | **Length — حساب عدد أحرف النص** | `len("Cairo")` | `5` |
| `.upper()` | **تحويل الحروف إلى كبار** | `"cairo".upper()` | `"CAIRO"` |
| `.lower()` | **تحويل الحروف إلى صغيرة** | `"PYTHON".lower()` | `"python"` |
| `.strip()` | **تنظيف المسافات من الأطراف** | `"  hi  ".strip()` | `"hi"` |
| `.replace(a, b)` | **استبدال جزء من النص** | `"I like C++".replace("C++", "Python")` | `"I like Python"` |
| `.split(sep)` | **تقسيم النص إلى قائمة كلمات** | `"a,b,c".split(",")` | `['a', 'b', 'c']` |

### Example Code — مثال شامل
```python
first_name = "Ibrahim"
# تخزين الاسم الأول

last_name = "El Shishtawy"
# تخزين اسم العائلة

full_name = first_name + " " + last_name
# دمج النصين مع مسافة بينهما

print("Full Name:", full_name)
# طباعة الاسم الكامل

print("Length:", len(full_name))
# طباعة عدد حروف الاسم الكامل

print("Cleaned:", "  hello  ".strip())
# طباعة النص بعد إزالة المسافات الفارغة الجانبية
```

---

## 10. العمليات الحسابية والأعداد (Arithmetic Operations & Numbers)

### Arithmetic Operators — المعاملات الحسابية

| Operator | Meaning — المعنى | Example | Output |
| :--- | :--- | :--- | :--- |
| `+` | الجمع (Addition) | `10 + 5` | `15` |
| `-` | الطرح (Subtraction) | `10 - 5` | `5` |
| `*` | الضرب (Multiplication) | `4 * 3` | `12` |
| `/` | القسمة العادية (Float Division) | `10 / 4` | `2.5` |
| `//` | قسمة الأعداد الصحيحة (Floor Division) | `10 // 4` | `2` |
| `%` | باقي القسمة (Modulus) | `10 % 3` | `1` |
| `**` | الأس (Exponentiation) | `2 ** 3` | `8` |

### ⚠️ الفرق الحاسم بين `/` و `//`
* **`/` (Float Division):** تُرجع دائماً نتيجة كعدد عشري `float` حتى لو كانت الأرقام تقبل القسمة بدون باقٍ (`10 / 2` تعطي `5.0`).
* **`//` (Floor Division):** تُسقط الجزء العشري وتُرجع فقط الرقم الصحيح بدون تقريب أعلى (`10 // 4` تعطي `2`).

---

## 11. رموز الهروب (Escape Characters)

تُستخدم علامة السلاش العكسية `\` لدمج رموز خاصة داخل النص بدون إلغاء النص.

| Escape Code | Meaning — المعنى |
| :--- | :--- |
| `\n` | سطر جديد (Newline) |
| `\t` | مسافة جدولة (Tab) |
| `\\` | طباعة السلاش العكسي نفسه `\` |
| `\"` | طباعة علامة تنصيص مزدوجة `"` داخل نص مزدوج |
| `\'` | طباعة علامة تنصيص فردية `'` |

### Example — مثال
```python
message = "Welcome to Python!\nThis is Lecture 02.\tEnjoy coding."
# استخدام n\ لسطر جديد و t\ لمسافة جدولة tab

print(message)
# طباعة المخرجات المنسقة
```

---

## 12. تنسيق النصوص الحديث (f-strings)

### Concept — المفهوم
طريقة حديثة وسريعة وسهلة لتنسيق النصوص ودمج المتغيرات والعمليات الحسابية داخل النص بدلاً من عمليات الدمج المعقدة.

### Syntax — طريقة الكتابة
نضع الحرف `f` قبل علامة التنصيص الفاتحة، ونكتب أسماء المتغيرات داخل أقواس مجعدة `{variable_name}`.

### Example — مثال
```python
name = "Ibrahim"
# تخزين الاسم

age = 20
# تخزين العمر

gpa = 3.854
# تخزين المعدل

print(f"My name is {name} and I am {age} years old.")
# دمج المتغيرات مباشرة داخل النص باستخدام f-string

print(f"GPA (rounded): {gpa:.2f}")
# تقريب عدد الخانات العشرية إلى رقمين باستخدام .2f
```

---

## 13. الملخص والأخطاء الشائعة (Cheat Sheet & Common Mistakes)

### Quick Cheat Sheet — ملخص سريع

```python
# 1. Variables & Types
name = "Ali"             # str
age = 20                # int
gpa = 3.5               # float
is_active = True        # bool

# 2. Input & Casting
user_age = int(input("Enter age: "))

# 3. Output
print(f"User {name} is {user_age} years old.")
```

### Top Common Mistakes — أخطاء شائعة يجب تجنبها

1. **نسيان تحويل مدخلات `input()`:**
   * ❌ `sum = input("Num 1: ") + input("Num 2: ")` → سيربط النصين بجانب بعضهما!
   * ✅ `sum = int(input("Num 1: ")) + int(input("Num 2: "))`
2. **خلط أسماء المتغيرات بحالة الأحرف (Case Sensitivity):**
   * ❌ تسمية المتغير `age` ومحاولة طباعة `Age`.
3. **تسمية المتغير بكلمة محجوزة:**
   * ❌ `class = "Class A"`
   * ✅ `class_name = "Class A"`
4. **جمع نص مع رقم مباشرة باستخدام `+`:**
   * ❌ `print("Age: " + 20)`
   * ✅ `print("Age: " + str(20))` أو `print("Age:", 20)` أو `print(f"Age: {20}")`

---

## 14. خريطة الطريق للمحاضرات القادمة (Roadmap Ahead)

كل ما تعلمته اليوم في **Lecture 02** يشكل الأحجار الأساسية لبناء النظم البرمجية المعقدة:

```text
Lecture 02: Fundamentals (Variables & Data Types)
    ↓
Lecture 03: Decision Making (if / else Statements)
    ↓
Lecture 04: Loops & Iterations (for / while)
    ↓
Lecture 05-07: Data Structures (Lists, Tuples, Dicts)
    ↓
Lecture 08: Functions (Modular Code)
    ↓
Phase 02: OOP & File System & Databases & APIs
    ↓
Phase 03-04: Building Complete Backend Systems & Real-World Projects
```

تذكر دائماً: **البرمجة تُتعلم بالتطبيق العملي وكتابة الأكواد باليد! 🚀**

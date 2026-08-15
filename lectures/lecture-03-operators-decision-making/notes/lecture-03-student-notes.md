# 📘 Lecture 03 — Operators & Decision Making (مذكرة الطالب الشاملة)

**Instructor**: Ibrahim El Shishtawy  
**Course**: Python Programming Course  
**Target Audience**: Beginner Students (16–20 Years Old)  
**Duration**: 60 Minutes

---

## 🎯 الهدف الرئيسي من المحاضرة (Main Objective)

في المحاضرتين السابقتين، تعلمت كيفية تخزين البيانات في **Variables** وأنواع البيانات **Data Types**، وكيفية قراءة البيانات من المستخدم بـ `input()` وطباعتها بـ `print()`.

في هذه المحاضرة، ستنتقل من مجرد كتابة برامج "ثابتة" تنفذ الأوامر سطراً بسطر بالترتيب، إلى كتابة **برامج ذكية تستطيع اتخاذ قرارات متغيرة بناءً على البيانات**.

مخطط تفكير أي برنامج ذكي يتخذ قراراً:

$$\text{Input (مدخلات)} \longrightarrow \text{Processing (معالجة)} \longrightarrow \text{Decision (قرار)} \longrightarrow \text{Output (مخرجات)}$$

---

## 📚 قائمة الموضوعات (Topics)

1. [Arithmetic Operators — العمليات الحسابية](#1-arithmetic-operators--العمليات-الحسابية)
2. [Assignment Operators — معاملات التخصيص](#2-assignment-operators--معاملات-التخصيص)
3. [Comparison Operators — معاملات المقارنة](#3-comparison-operators--معاملات-المقارنة)
4. [Logical Operators — المعاملات المنطقية](#4-logical-operators--المعاملات-المنطقية)
5. [if Statement — الشرط البسيط](#5-if-statement--الشرط-البسيط)
6. [else Statement — الشرط والبديل](#6-else-statement--الشرط-والبديل)
7. [elif Statement — الشروط المتعددة](#7-elif-statement--الشروط-المتعددة)
8. [Nested Conditions — الشروط المتداخلة](#8-nested-conditions--الشروط-المتداخلة)
9. [Conditional Expressions — التعبير الشرطي المختصر](#9-conditional-expressions--التعبير-الشرطي-المختصر)
10. [Basic Validation — التحقق من صحة البيانات](#10-basic-validation--التحقق-من-صحة-البيانات)

---

## 1️⃣ ARITHMETIC OPERATORS — العمليات الحسابية

المعاملات الحسابية تُستخدم لإجراء العمليات الرياضية على الأرقام (`int` و `float`).

### الجدول المرجعي للمعاملات الحسابية

| الرمز (Symbol) | الاسم (Name) | الوظيفة (Function) | مثال (Example) | النتيجة (Output) |
| :---: | :---: | :---: | :---: | :---: |
| `+` | Addition | الجمع | `10 + 5` | `15` |
| `-` | Subtraction | الطرح | `10 - 5` | `5` |
| `*` | Multiplication | الضرب | `10 * 5` | `50` |
| `/` | Float Division | القسمة العادية (تُرجع دائماً float) | `10 / 4` | `2.5` |
| `//` | Floor Division | القسمة الصحيحة (تتجاهل الكسر) | `10 // 4` | `2` |
| `%` | Modulus | باقي القسمة | `10 % 4` | `2` |
| `**` | Exponentiation | الأسس | `2 ** 3` | `8` |

### الشرح التفصيلي مع الفروق الجوهرية:

#### أ. الجمع والطرح والضرب (`+`, `-`, `*`)
تنفذ العمليات الرياضية العادية المباشرة.

#### ب. الفرق الحاسِم بين القسمة العادية (`/`) والقسمة الصحيحة (`//`) وباقي القسمة (`%`):

```python
a = 15
# تخزين الرقم 15 داخل المتغير a

b = 4
# تخزين الرقم 4 داخل المتغير b

print(a / b)
# القسمة العادية: يعطي 3.75 (نوع البيانات دائماً float)

print(a // b)
# القسمة الصحيحة Floor Division: يحذف الكسر تماماً ويعطي 3 (نوع البيانات int)

print(a % b)
# باقي القسمة Modulus: يقسم 15 على 4 (فيها 3 وتفيض 3) فيكون الباقي 3
```

> 💡 **فائدة Modulus (`%`)**: تُستخدم بشكل أساسي لمعرفة هل الرقم زوجي أم فردي (`num % 2 == 0`).

#### ج. الأسس (`**`)
`2 ** 4` تعني $2 \times 2 \times 2 \times 2 = 16$.

---

## 2️⃣ ASSIGNMENT OPERATORS — معاملات التخصيص والإسناد

تُستخدم الإسناد لتخزين أو تحديث القيم داخل المتغيرات.

| المعامل | التعبير المختصر | التعبير المكافئ الصريح | التوضيح |
| :---: | :---: | :---: | :---: |
| `=` | `x = 10` | `x = 10` | إسناد قيمة 10 لـ x |
| `+=` | `x += 5` | `x = x + 5` | إضافة 5 على قيمة x الحالية |
| `-=` | `x -= 3` | `x = x - 3` | طرح 3 من قيمة x الحالية |
| `*=` | `x *= 2` | `x = x * 2` | مضاعفة قيمة x مرتين |
| `/=` | `x /= 4` | `x = x / 4` | قسمة قيمة x على 4 (تحولها لـ float) |
| `//=` | `x //= 2` | `x = x // 2` | قسمة صحيحة لـ x على 2 |
| `%=` | `x %= 3` | `x = x % 3` | تخزين باقي قسمة x على 3 |
| `**=` | `x **= 2` | `x = x ** 2` | رفع قيمة x للأس 2 |

### مثال توضيحي:
```python
score = 50
# تخزين القيمة الابتدائية 50

score += 10
# زيادة 10 نقاط لتصبح القيمة 60

score *= 2
# مضاعفة النقاط لتصبح القيمة 120

print(score)
# طباعة النتيجة النهاية 120
```

---

## 3️⃣ COMPARISON OPERATORS — معاملات المقارنة

تُستخدم لمقارنة قيمتين، ويكون الناتج دائماً قيمة منطقية Boolean: **`True`** (صحيح) أو **`False`** (خطأ).

| الرمز | المعنى بالإنجليزية | المعنى بالعربية | مثال | النتيجة (لو x=10, y=20) |
| :---: | :---: | :---: | :---: | :---: |
| `==` | Equal to | يساوي | `x == y` | `False` |
| `!=` | Not Equal to | لا يساوي | `x != y` | `True` |
| `>` | Greater Than | أكبر من | `x > y` | `False` |
| `<` | Less Than | أصغر من | `x < y` | `True` |
| `>=` | Greater Than or Equal | أكبر من أو يساوي | `x >= 10` | `True` |
| `<=` | Less Than or Equal | أصغر من أو يساوي | `y <= 20` | `True` |

### ⚠️ نقطة جوهرية للمبتدئين: الفرق بين `=` و `==`

- **`=` (Single Equal)**: معامل تخصيص Assignment — يُستخدم لوضع قيمة داخل متغير. (مثال: `age = 18`).
- **`==` (Double Equal)**: معامل مقارنة Comparison — يُستخدم للسؤال: هل القيمتان متساويتان؟ (مثال: `age == 18`).

---

## 4️⃣ LOGICAL OPERATORS — المعاملات المنطقية

تُستخدم لربط أكثر من شرط معاً (`and`, `or`) أو لعكس الشرط (`not`).

### 1. `and` (معامل "وَ"):
يشترط تحقق **جميع الشروط** ليعطي `True`. إذا فشل شرط واحد يُعطي `False`.

### 2. `or` (معامل "أَوْ"):
يكفي تحقق **شرط واحد فقط** ليعطي `True`. يعطي `False` فقط إذا فشلت كل الشروط.

### 3. `not` (معامل "العكس"):
يعكس القيمة المنطقية؛ يحول `True` إلى `False` ويحول `False` إلى `True`.

### 📊 جداول الحقيقة (Truth Tables)

#### جدول `and`:
- `True and True` $\rightarrow$ **`True`**
- `True and False` $\rightarrow$ **`False`**
- `False and True` $\rightarrow$ **`False`**
- `False and False` $\rightarrow$ **`False`**

#### جدول `or`:
- `True or True` $\rightarrow$ **`True`**
- `True or False` $\rightarrow$ **`True`**
- `False or True` $\rightarrow$ **`True`**
- `False or False` $\rightarrow$ **`False`**

#### جدول `not`:
- `not True` $\rightarrow$ **`False`**
- `not False` $\rightarrow$ **`True`**

---

## 5️⃣ if STATEMENT — الشرط البسيط

تُستخدم `if` لتنفيذ كود معين **فقط إذا كان الشرط صحيحاً (`True`)**.

### الهيكل البنائي (Syntax):
```python
if condition:
    # Code block to execute when condition is True
```

### عناصر جملة `if` الأساسية:
1. **`if` Keyword**: الكلمة المحجوزة لبدء الشرط.
2. **`Condition`**: التعبير الشرطي الذي يعيد `True` أو `False`.
3. **Colon `:`**: النقطتان الرأسيتان (إلزامية في بايثون وتعني بدء البلوك).
4. **Indentation (المسافة البادئة)**: 4 مسافات مسافة بادئة لتحديد الأسطر التابعة للجملة الشرطية.

```python
age = 20
# تخزين عمر المستخدم

if age >= 18:
    # التحقق هل العمر 18 أو أكبر
    print("Access Granted")
    # طباعة مسموح بالدخول (تنظر فقط إذا تحقق الشرط)
```

---

## 6️⃣ else STATEMENT — الشرط والبديل

تُستخدم `else` لتحديد كود بديل ينفذ **عندما يكون شرط `if` خفيضاً (`False`)**.

```python
age = 15
# تخزين العمر

if age >= 18:
    # فحص شرط البالغين
    print("You can vote")
    # ينفذ لو كان العمر >= 18
else:
    # ينفذ في جميع الحالات الأخرى (العمر أقل من 18)
    print("You are too young to vote")
    # طباعة رسالة الرفض
```

---

## 7️⃣ elif STATEMENT — الشروط المتعددة

تُستخدم `elif` (اختصار **Else If**) عندما يكون لدينا أكثر من احتمال أو شرط نود فحصها بالتتابع.

```python
score = 85
# درجة الطالب

if score >= 90:
    # التقدير الأول
    print("Grade: A")
elif score >= 80:
    # التقدير الثاني (ينفذ فقط لو فشل الشرط الأول)
    print("Grade: B")
elif score >= 70:
    # التقدير الثالث
    print("Grade: C")
else:
    # ينفذ إذا فشلت جميع الشروط السابقة
    print("Grade: Fail")
```

---

## 8️⃣ NESTED CONDITIONS — الشروط المتداخلة

تحدث عندما نضع جملة `if` داخل جملة `if` أخرى. نلجأ إليها عندما يعتمد فحص الشرط الثاني على نجاح الشرط الأول.

```python
age = 20
# العمر

has_id = True
# هل يمتلك بطاقة هوية

if age >= 18:
    # الشرط الخارجي: التأكد من السن أولاً
    if has_id:
        # الشرط الداخلي: التأكد من الهوية
        print("Welcome inside!")
    else:
        print("Please show your ID card.")
else:
    print("Entry denied. Underage.")
```

---

## 9️⃣ CONDITIONAL EXPRESSIONS — التعبير الشرطي المختصر (Ternary Operator)

طريقة مختصرة لكتابة `if-else` البسيطة في سطر واحد لتحديد قيمة متغير.

### Syntax:
$$\text{variable} = \text{value\_if\_true} \mathbf{\text{ if }} \text{condition} \mathbf{\text{ else }} \text{value\_if\_false}$$

### مثال:
```python
age = 20
# تخزين العمر

status = "Adult" if age >= 18 else "Minor"
# تحديد الحالة في سطر واحد

print(status)
# طباعة Adult
```

---

## 🔟 BASIC VALIDATION — التحقق من صحة البيانات

التحقق من صحة البيانات (Validation) يعني فحص المدخلات التأكد من أنها صحيحة ومنطقية **قبل** إدخالها في أجزاء البرنامج الرئيسية.

```python
raw_age = input("Enter your age: ")
# قراءة العمر كنص

age = int(raw_age)
# تحويله لعدد صحيح

if age < 0 or age > 120:
    # فحص منطقية العمر
    print("Error: Invalid age range!")
else:
    print(f"Age {age} accepted successfully.")
```

---

## ⚠️ COMMON BEGINNER MISTAKES — الأخطاء الشائعة للمبتدئين

### 1. كتابة `=` بدل `==` في الشرط
❌ **Wrong**:
```python
if age = 18:
    print("Adult")
```
✔️ **Correct**:
```python
if age == 18:
    # استخدام == للمقارنة
    print("Adult")
```

### 2. نسيان النقطتين الرأسيتين `:`
❌ **Wrong**:
```python
if age >= 18
    print("Adult")
```
✔️ **Correct**:
```python
if age >= 18:
    # عدم نسيان :
    print("Adult")
```

### 3. خطأ في Indentation
❌ **Wrong**:
```python
if age >= 18:
print("Adult")
```
✔️ **Correct**:
```python
if age >= 18:
    print("Adult")
    # إضافة 4 مسافات
```

### 4. مقارنة String مع Integer بدون تحويل النوع
❌ **Wrong**:
```python
age = input("Enter age: ")
if age >= 18:
    print("Adult")
```
✔️ **Correct**:
```python
age = int(input("Enter age: "))
# تحويل النص لـ int قبل المقارنة
if age >= 18:
    print("Adult")
```

---

## ⏱️ 60-Minute Lecture Schedule

| الوقت | الموضوع |
| :---: | :--- |
| **00 - 05 min** | مراجعة سريعة على Lecture 02 (Variables, Input, Types) |
| **05 - 15 min** | Arithmetic Operators & Assignment Operators |
| **15 - 25 min** | Comparison Operators & Logical Operators |
| **25 - 40 min** | Decision Making (`if`, `elif`, `else`) |
| **40 - 50 min** | Nested Conditions & Conditional Expressions |
| **50 - 55 min** | Basic Data Validation |
| **55 - 60 min** | Mini Challenge & Wrap-up |

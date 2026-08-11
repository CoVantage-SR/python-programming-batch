# Exercises — Lecture 02: Python Fundamentals

**Course:** Python Programming Course  
**Instructor:** Ibrahim El Shishtawy  

---

## 📝 قائمة التمارين (Exercise List)

---

### 🟢 Exercise 01 — Very Easy: Welcome Banner
**المطلوب:**
اكتب برنامجاً يقوم بطباعة اسمك وتخصصك والمدينة التي تعيش فيها، بحيث تكون كل معلومة في سطر مستقل، ثم اضف خطاً فاصلاً بين المعلومات باستخدام تكرار الرمز `=` 30 مرة.

**المتطلبات (Requirements):**
- استخدام الدالة `print()`.
- استخدام معامل التكرار `*` لإنشاء الخط الفاصل.

**Sample Output (المخرجات المتوقعة):**
```text
Name: Ali Ahmed
Specialty: Computer Science
City: Alexandria
==============================
```

---

### 🟢 Exercise 02 — Very Easy: Formatted Dates
**المطلوب:**
لديك الأرقام التالية المخزنة في متغيرات:
`year = 2026`, `month = 8`, `day = 15`.
قم بطباعة التاريخ على الشاشة بالنسق التالي: `2026/08/15` باستخدام المعامل `sep` داخل الدالة `print()`.

**Sample Output (المخرجات المتوقعة):**
```text
2026/8/15
```

---

### 🔵 Exercise 03 — Easy: Rectangle Perimeter & Area
**المطلوب:**
اكتب برنامجاً يطلب من المستخدم إدخال طول المستطيل (Length) وعرضه (Width) كأرقام صحيحة، ثم يحسب ويطبع مساحة المستطيل ومحيطه.

**القوانين الرياضية:**
* المساحة (Area) = الطول × العرض
* المحيط (Perimeter) = 2 × (الطول + العرض)

**Sample Input / Output:**
```text
Enter length: 10
Enter width: 5
Area of Rectangle: 50
Perimeter of Rectangle: 30
```

---

### 🔵 Exercise 04 — Easy: Age in Months and Days
**المطلوب:**
اكتب برنامجاً يستقبل عمر المستخدم بالسنين (عدد صحيح int)، ثم يقوم بحساب عمره التقريبي بالشهور والأيام.

**افتراضات حسابية:**
* السنة = 12 شهراً
* السنة = 365 يوماً

**Sample Input / Output:**
```text
Enter your age in years: 20
Your age in months: 240 months
Your age in days: 7300 days
```

---

### 🟡 Exercise 05 — Medium: Bill Calculator with Tip & Tax
**المطلوب:**
قم بكتابة برنامج يحسب الفاتورة الكلية لمطعم.
البرنامج يطلب من المستخدم:
1. قيمة الفاتورة الأساسية (مثال: 200.0).
2. نسبة الضريبة (مثال: 14% تُحسب كـ `0.14 * Bill`).
3. نسبة الخدمة/الإكرامية (مثال: 10% تُحسب كـ `0.10 * Bill`).

ثم يعرض التكلفة الكلية الإجمالية بدقة خانتين عشريتين باستعمال `f-string`.

**Sample Input / Output:**
```text
Enter bill total amount: 250.0
Tax amount (14%): 35.0 EGP
Tip amount (10%): 25.0 EGP
Total Final Amount: 310.00 EGP
```

---

### 🟡 Exercise 06 — Medium: String Cleaner & Formatter
**المطلوب:**
اكتب برنامجاً يطلب من المستخدم إدخال اسم مستخدم (Username) يحتوي على مسافات زائدة وحروف غير منتظمة (مثال: `"   iBrAhIm_eL_sHiShTaWy   "`).
يقوم البرنامج بالآتي:
1. إزالة المسافات الزائدة من البداية والنهاية باستخدام `.strip()`.
2. تحويل جميع الأحرف إلى صغيرة `.lower()`.
3. حساب طول النص النظيف باستخدام `len()`.
4. التحقق مما إذا كان النص يحتوي كلمة `"shishtawy"` وعرض نتيجة منطقية `True/False`.

**Sample Input / Output:**
```text
Enter username:    iBrAhIm_eL_sHiShTaWy   
Cleaned Username: ibrahim_el_shishtawy
Username Length: 20 characters
Contains 'shishtawy': True
```

---

### 🔴 Exercise 07 — Mini Challenge: Simple Shopping Cart System
**المطلوب:**
اكتب برنامجاً يمثل نظام سلة مشتريات مبسط لمنتج واحد.
يطلب البرنامج من المستخدم:
* اسم المنتج (Item Name)
* سعر الوحدة (Unit Price)
* الكمية المطلوبة (Quantity)

يقوم البرنامج بحساب التكلفة الإجمالية (`Price * Quantity`)، وتطبيق خصم 10% إذا كانت التكلفة الإجمالية أكثر من 500 جنيه.

*(ملاحظة تلميحية: حساب الخصم يتم عبر العملية الحسابية المباشرة `total * 0.9`)*.

**Sample Output:**
```text
Item Name: Laptop Stand
Unit Price: 300.0
Quantity: 2
Original Total: 600.0 EGP
Discounted Price (10% off): 540.00 EGP
```

---

### 🔴 Exercise 08 — Mini Challenge: Full Student ID Card Generator
**المطلوب:**
قم بإنشاء كود يتولى طباعة بطاقة تعريف طالب متكاملة (Student ID Card) من خلال استقبال البيانات التالية عبر `input()`:
1. Full Name
2. ID Number
3. Department
4. GPA

ثم طباعة البطاقة في إطار منسق وجميل باستخدام رموز `=` و `-` والدالة `upper()` و `f-strings`.

**Sample Output:**
```text
==================================================
              STUDENT IDENTIFICATION CARD         
==================================================
Name       : IBRAHIM EL SHISHTAWY
ID Number  : CS-2026-904
Department : SOFTWARE ENGINEERING
GPA Status : 3.85 / 4.00
==================================================
```

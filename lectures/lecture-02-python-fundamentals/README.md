# Lecture 02 — Python Fundamentals

**Course:** Python Programming Course  
**Instructor:** Ibrahim El Shishtawy  
**Target Audience:** Beginner Students (Ages 16–20)  

---

## 🎯 Learning Objectives (أهداف المحاضرة)

في نهاية هذه المحاضرة، سيكون الطالب قادرًا على:

1. **فهم الكود المصدري وقواعد بايثون (Source Code & Syntax):** معرفة كيفية تحويل التعليمات إلى كود قابل للتنفيذ والتعرف على الأسماء المحجوزة (Keywords) والمعرفات (Identifiers).
2. **استخدام الدالة `print()` الاحترافية:** التحكم في المخرجات وتعديل الخصائص `sep` و `end` وسلوكيات الطباعة في السطر الواحد أو أسطر متعددة.
3. **تطبيق التعليقات (Comments):** استخدام `#` والـ Docstrings لتوثيق الكود وتوضيح القرارات البرمجية.
4. **التعامل مع المتغيرات والثوابت (Variables & Constants):** إنشاء متغيرات، إعادة تعيين قيمها، وتطبيق قواعد التسمية المعيارية (Snake Case و UPPERCASE للثوابت).
5. **فحص والتمييز بين أنواع البيانات (Data Types):** التمييز بين النصوص `str` والأعداد الصحيحة `int` والأعداد العشرية `float` والقيم المنطقية `bool` و `None` باستخدام الدالة `type()`.
6. **استقبال البيانات والتأكد من أنواعها (`input()` & Casting):** فهم حقيقة أن `input()` تٌرجع نصوصاً دائماً، والقدرة على تحويل الأنواع باستخدام `int()`, `float()`, `str()`, `bool()`.
7. **إجراء العمليات الأساسية على النصوص (String Operations):** استخدام الدمج `+` والتكرار `*` وفحص العضوية `in` وحساب الطول `len()` واستخدام الدوال `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.split()`.
8. **التمييز بين معاملات القسمة (`/` vs `//`):** إدراك الفرق بين القسمة العشري وقسمة الأعداد الصحيحة ومعامل الأس والماكولوس `%`.
9. **تنسيق النصوص باستخدام f-strings:** دمج المتغيرات والعمليات الحسابية داخل النصوص بطريقة منظمة وحديثة.
10. **بناء برنامج متكامل (Mini Project):** تطوير نظام `Student Information System` يعتمد على المدخلات والمعالجة وعرض البيانات المنسقة.

---

## 📚 Topics Covered (الموضوعات)

- Python Syntax & Source Code
- Identifiers & Keywords
- The `print()` function (`sep` & `end`)
- Single & Multi-line Comments
- Variables & Constants
- Data Types (`str`, `int`, `float`, `bool`, `None`) & `type()`
- User Input with `input()`
- Type Conversion (Casting)
- String Basics & Methods
- Arithmetic Operations (`/` vs `//`, `%`, `**`)
- Escape Characters (`\n`, `\t`, `\\`, `\"`, `\'`)
- String formatting with `f-strings`

---

## 💻 Code Examples (الأمثلة التوضيحية)

توجد الأكواد مقسمة في مجلد [examples/](examples/) إلى ملفات مستقلة قابلة للتشغيل المباشر تحتوي على تعليقات شارحة باللغة العربية تحت الأسطر البرمجية:

1. [01_print.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/01_print.py): طباعة البيانات، الفواصل `sep` ونهايات الأسطر `end`.
2. [02_comments.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/02_comments.py): التعليقات أحادية ومتعددة الأسطر.
3. [03_variables.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/03_variables.py): إنشاء المتغيرات، قواعد التسمية والثوابت.
4. [04_data_types.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/04_data_types.py): أنواع البيانات والدالة `type()`.
5. [05_input.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/05_input.py): استقبال البيانات وحقيقة إرجاع `input()` للنصوص.
6. [06_type_conversion.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/06_type_conversion.py): تحويل الأنواع (Casting).
7. [07_strings.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/07_strings.py): عمليات ودوال النصوص وتأثير رموز الهروب.
8. [08_f_strings.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/08_f_strings.py): تنسيق النصوص الحديث باستخدام f-strings.
9. [09_mini_project.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/examples/09_mini_project.py): تطبيق كود مشروع نظام معلومات الطالب Student Information System.

---

## 📖 Lecture Notes (المذكرات)

- **Student Notes:** [notes/lecture-02-student-notes.md](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/notes/lecture-02-student-notes.md)  
  مذكرة دراسية متكاملة ومنسقة للطلاب توضح المفاهيم بأمثلة وجداول وأسئلة مراجعة بدون عبارات توجيهية للمدرس.
- **Teacher Notes:** [notes/lecture-02-teacher-notes.md](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/notes/lecture-02-teacher-notes.md)  
  دليل شرح المحاضر الذي يتضمن الخطة الزمنية (60 دقيقة)، خطوات البث المباشر (Live Coding)، الأخطاء المتوقعة وكيفية الاستجابة لها والتحدي التفاعلي السريع.

---

## 🧪 Exercises (التمارين)

تتوفر مجموعة من التمارين متدرجة الصعوبة في ملف [exercises/exercises.md](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-02-python-fundamentals/exercises/exercises.md):
- **Very Easy (2 Exercises):** طباعة بيانات وتنسيق تواريخ.
- **Easy (2 Exercises):** حساب محيط ومساحة المستطيل وحساب الشهور والأيام.
- **Medium (2 Exercises):** حساب فاتورة المطعم وتنظيف النصوص.
- **Mini Challenge (2 Exercises):** سلة مشتريات مبسطة وبطاقة تعريف الطالب.

---

## 🚀 Mini Project Overview

### Student Information System (نظام معلومات الطالب)
برنامج تفاعلي يطلب بيانات الطالب التالية عبر الواجهة النصية:
- Full Name
- Age
- City
- Course
- Score

يقوم البرنامج بمعالجة البيانات وتحويل الأنواع ومسح المسافات، ثم يعرض تقريراً رسمياً شتملاً على تقدير سنة الميلاد والنتيجة المنسقة بدقة باستخدام `f-strings`.

---

## ⚙️ How to Run Examples (طريقة التشغيل)

قم بفتح المجلد عبر منفذ الأوامر (Terminal / Command Prompt) ثم شغّل الملفات كالتالي:

```bash
# تشغيل مثال الطباعة
python lectures/lecture-02-python-fundamentals/examples/01_print.py

# تشغيل المشروع المصغر
python lectures/lecture-02-python-fundamentals/examples/09_mini_project.py
```

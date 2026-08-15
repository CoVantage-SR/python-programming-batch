# Mini Project — Student Grade & Admission System

## 📌 Project Overview
The **Student Grade & Admission System** is a real-world Python application designed for **Lecture 03 — Operators & Decision Making**.
This project prompts the user to enter student data (Name, Age, Exam Score), performs robust input validation, evaluates academic performance, calculates grades, checks pass/fail status, and determines college admission eligibility based on nested business rules.

---

## 🎯 Learning Goals Tested
1. Receiving and converting user inputs (`input()`, `int()`, `float()`).
2. Data validation using **Comparison Operators** (`<`, `>`, `<=`, `>=`) and **Logical Operators** (`or`, `and`).
3. Decision making logic using `if`, `elif`, `else`.
4. Multilevel decisions using **Nested Conditions**.
5. Formatted output generation using **f-strings**.

---

## ⚙️ Business Rules & Requirements
- **Age Bounds**: Age must be between `1` and `100`.
- **Score Bounds**: Exam score must be between `0.0` and `100.0`.
- **Grade Scale**:
  - `Score >= 90`: Grade A (Excellent) — PASSED
  - `Score >= 80`: Grade B (Very Good) — PASSED
  - `Score >= 70`: Grade C (Good) — PASSED
  - `Score >= 50`: Grade D (Pass) — PASSED
  - `Score < 50`: Grade F (Fail) — FAILED
- **Admission Criteria**:
  - Minimum Age required: **17 Years**
  - Minimum Score required: **70.0%**

---

## 🚀 How to Run the Project
Navigate to the mini-project directory and execute using Python 3:

```bash
python student_grade_system.py
```

### Sample Output (Success Case)
```text
==================================================
   🎓 STUDENT GRADE & ADMISSION SYSTEM 🎓   
==================================================
Enter Student Full Name: Ahmed Ali
Enter Student Age: 18
Enter Exam Score (0 - 100): 85.5

==================================================
         📋 OFFICIAL EVALUATION REPORT          
==================================================
Student Name      : Ahmed Ali
Student Age       : 18 Years Old
Exam Score        : 85.5 / 100
Academic Grade    : B (Very Good - جيد جداً)
Exam Status       : PASSED (ناجح)
Admission Status  : ACCEPTED (مقبول بالكلية)
==================================================
```

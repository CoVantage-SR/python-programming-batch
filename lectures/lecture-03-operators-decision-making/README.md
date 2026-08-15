# Lecture 03 — Operators & Decision Making

> **Course**: Python Programming Course  
> **Instructor**: Ibrahim El Shishtawy  
> **Duration**: 60 Minutes  
> **Target Audience**: Beginner Students (16–20 Years Old)

---

## 🎯 Learning Objectives

By the end of this lecture, students will be able to:
1. Understand and apply all core Python **Operators** (Arithmetic, Assignment, Comparison, Logical).
2. Differentiate between `/`, `//`, `%`, and `**` with precision.
3. Master decision making using `if`, `elif`, and `else`.
4. Understand program flow, condition evaluation, and Python's strict **Indentation** system.
5. Implement **Nested Conditions** and **Conditional Expressions** (Ternary Operator).
6. Build basic **Data Validation** routines to handle invalid user inputs safely.
7. Avoid top 10 common beginner mistakes (such as `=` vs `==`).

---

## 📚 Topics Covered

1. **Arithmetic Operators**: `+`, `-`, `*`, `/`, `//`, `%`, `**`
2. **Assignment Operators**: `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`
3. **Comparison Operators**: `==`, `!=`, `>`, `<`, `>=`, `<=`
4. **Logical Operators**: `and`, `or`, `not`
5. **if Statement**: Syntax, condition, colon `:`, indentation, and execution block
6. **else Statement**: Dual-branch decisions and fallback execution
7. **elif Statement**: Multi-branch decision chains
8. **Nested Conditions**: Conditions inside conditions vs logical `and`
9. **Conditional Expressions**: Short-hand ternary operator (`x if condition else y`)
10. **Basic Validation**: Input verification and range checking

---

## 📁 Repository Structure

```text
lecture-03-operators-decision-making/
├── README.md                               # Lecture overview & guide
├── notes/
│   ├── lecture-03-student-notes.md        # Comprehensive student study guide
│   ├── lecture-03-teacher-notes.md        # Detailed delivery blueprint for instructor
│   └── cheat_sheet.md                      # Quick reference syntax guide
├── examples/
│   ├── 01_arithmetic_operators.py
│   ├── 02_assignment_operators.py
│   ├── 03_comparison_operators.py
│   ├── 04_logical_operators.py
│   ├── 05_if.py
│   ├── 06_if_else.py
│   ├── 07_elif.py
│   ├── 08_nested_conditions.py
│   ├── 09_conditional_expression.py
│   └── 10_validation.py
├── exercises/
│   ├── exercises.md                        # 8 practice exercises for students
│   └── solutions/                          # Full runnable solutions with Arabic comments
│       ├── ex01_arithmetic_calculator.py
│       ├── ex02_even_odd.py
│       ├── ex03_positive_negative_zero.py
│       ├── ex04_age_classification.py
│       ├── ex05_student_grade.py
│       ├── ex06_login_validation.py
│       ├── ex07_discount_calculator.py
│       └── ex08_mini_challenge.py
└── mini-project/
    ├── README.md                           # Mini-project specifications & rules
    └── student_grade_system.py             # Complete Student Grade & Admission System
```

---

## 💻 Code Examples

All Python code files in `examples/` are clean, self-contained, fully runnable, and feature **line-by-line Arabic comments directly underneath every line of code**.

- [01_arithmetic_operators.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/01_arithmetic_operators.py) — Demonstrates all arithmetic operations.
- [02_assignment_operators.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/02_assignment_operators.py) — Demonstrates assignment shorthands.
- [03_comparison_operators.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/03_comparison_operators.py) — Demonstrates comparison operations and `=` vs `==`.
- [04_logical_operators.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/04_logical_operators.py) — Demonstrates `and`, `or`, `not` and truth tables.
- [05_if.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/05_if.py) — Simple `if` statement logic.
- [06_if_else.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/06_if_else.py) — Dual branch `if-else` execution flow.
- [07_elif.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/07_elif.py) — Multi-branch grading system using `elif`.
- [08_nested_conditions.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/08_nested_conditions.py) — Multi-level security access checks.
- [09_conditional_expression.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/09_conditional_expression.py) — Ternary operator shorthand syntax.
- [10_validation.py](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/examples/10_validation.py) — Basic input and boundary validation checks.

---

## 🧪 Exercises & Solutions

Students can work through 8 progressive exercises in [exercises.md](file:///e:/FlutterProjects/python-programming-batch/lectures/lecture-03-operators-decision-making/exercises/exercises.md).  
Complete, clean Python solutions are available in `exercises/solutions/`:
1. **Exercise 01**: Arithmetic Calculator
2. **Exercise 02**: Even or Odd Number Checker
3. **Exercise 03**: Positive / Negative / Zero Checker
4. **Exercise 04**: Age Classification System
5. **Exercise 05**: Student Grade Evaluation
6. **Exercise 06**: Login System Validation
7. **Exercise 07**: Store Discount Calculator
8. **Exercise 08**: Amusement Park Ticket Gate Challenge

---

## 🚀 Mini Project

A complete hands-on project: **Student Grade & Admission System** is provided in `mini-project/`.
It integrates `input()`, type casting, validation, `if-elif-else`, nested conditions, and formatted f-string reporting into a real-world academic evaluation system.

---

## ⚠️ Common Beginner Mistakes

1. Using `=` (Assignment) instead of `==` (Equality Comparison) inside `if`.
2. Forgetting the colon `:` at the end of `if`, `elif`, or `else` lines.
3. Incorrect Indentation (mixing spaces or writing code outside the block).
4. Comparing `str` with `int` without converting using `int()` or `float()`.
5. Using `and` instead of `or` (or vice versa) in range checks.
6. Placing `elif` conditions in out-of-order sequence (e.g. checking `>= 50` before `>= 90`).

---

## 📖 Navigation

- **Previous Lecture**: [Lecture 02 — Python Fundamentals](../lecture-02-python-fundamentals/README.md)
- **Next Lecture**: **Lecture 04 — Loops & Iteration** *(Coming Soon: Combining Operators & Conditions with `for` and `while` loops!)*

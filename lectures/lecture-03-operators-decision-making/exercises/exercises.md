# 🧪 Student Exercises — Lecture 03: Operators & Decision Making

> **Instructor**: Ibrahim El Shishtawy  
> **Course**: Python Programming Course  
> **Target Audience**: Beginner Students (16–20 Years Old)

---

## 📋 Instructions
- Solve each exercise in a separate Python script inside your workspace.
- Write clean Python 3 code.
- Add Arabic comments under each important line of code as learned in lecture.
- Validate inputs where necessary.

---

### 🔹 Exercise 01 — Arithmetic Calculator
**Goal**: Practice **Arithmetic Operators** (`+`, `-`, `*`, `/`, `//`, `%`, `**`).  
**Requirements**:
1. Write a script that prompts the user to input two integers `num1` and `num2`.
2. Compute and print:
   - Sum (`+`)
   - Difference (`-`)
   - Product (`*`)
   - Float division (`/`)
   - Integer division (`//`)
   - Remainder / Modulus (`%`)
   - Power / Exponent (`**`)

---

### 🔹 Exercise 02 — Even or Odd Number Checker
**Goal**: Practice **Modulus Operator** (`%`) and `if-else` decision making.  
**Requirements**:
1. Ask the user to enter any integer number.
2. Check if the number is **Even** (زوجي) or **Odd** (فردي) using the `%` operator.
3. Print `"Even Number"` if remainder when divided by 2 is `0`, otherwise print `"Odd Number"`.

---

### 🔹 Exercise 03 — Positive / Negative / Zero Checker
**Goal**: Practice **Comparison Operators** (`>`, `<`, `==`) and `if-elif-else`.  
**Requirements**:
1. Prompt the user to enter a number (float or integer).
2. Use `if`, `elif`, and `else` to check whether the number is:
   - Positive (موجب)
   - Negative (سالب)
   - Zero (صفر)
3. Print an appropriate message for each case.

---

### 🔹 Exercise 04 — Age Classification System
**Goal**: Practice multiple conditions with `elif`.  
**Requirements**:
1. Ask the user for their age as an integer.
2. Categorize the user based on age:
   - Age < 13: `"Child"` (طفل)
   - Age between 13 and 19: `"Teenager"` (مراهق)
   - Age between 20 and 59: `"Adult"` (بالغ)
   - Age >= 60: `"Senior Citizen"` (كبير السن)
3. Print the classification message.

---

### 🔹 Exercise 05 — Student Grade Evaluation
**Goal**: Practice `elif` logic with numeric thresholds.  
**Requirements**:
1. Ask the user for their exam score (0 to 100).
2. Evaluate score:
   - Score >= 90: `"Grade A"`
   - Score >= 80: `"Grade B"`
   - Score >= 70: `"Grade C"`
   - Score >= 50: `"Grade D"`
   - Score < 50: `"Grade F"`
3. Display the final grade.

---

### 🔹 Exercise 06 — Login System Validation
**Goal**: Practice **Logical Operators** (`and`, `not`) and string comparison.  
**Requirements**:
1. Store a predefined username (`"admin"`) and password (`"python123"`).
2. Ask the user to input their username and password.
3. Check if **both** username and password match using the `and` operator.
4. Print `"Login Successful! Welcome Admin."` on success, or `"Invalid Username or Password!"` on failure.

---

### 🔹 Exercise 07 — Store Discount Calculator
**Goal**: Practice **Comparison Operators**, **Arithmetic**, and `if-else`.  
**Requirements**:
1. Ask the user to input their total bill amount (`float`).
2. If total bill is **$100 or more**, apply a **10% discount**.
3. Otherwise, apply **no discount** (0%).
4. Calculate and print:
   - Original Bill
   - Discount Amount
   - Final Total after discount

---

### 🔹 Exercise 08 — Mini Challenge: Amusement Park Ticket Gate
**Goal**: Combine **Nested Conditions** and **Logical Operators**.  
**Requirements**:
1. Ask the user for:
   - Age (`int`)
   - Height in cm (`float`)
   - Has VIP Pass (`True`/`False` or `"yes"`/`"no"`)
2. Rules for ride access:
   - If user has VIP Pass (`"yes"`), grant immediate entry regardless of height or age.
   - Otherwise, user must be at least **12 years old** AND at least **140 cm tall** to ride.
3. Print detailed messages explaining access status and reasons.

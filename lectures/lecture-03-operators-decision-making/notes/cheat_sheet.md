# ⚡ Lecture 03 Cheat Sheet — Operators & Decision Making

> **Quick Reference Guide for Python Operators and Conditionals**

---

## 🔢 1. Arithmetic Operators
```python
a + b   # Addition (جمع)
a - b   # Subtraction (طرح)
a * b   # Multiplication (ضرب)
a / b   # Float Division (قسمة عادية -> float)
a // b  # Floor Division (قسمة صحيحة بدون كسر -> int)
a % b   # Modulus (باقي القسمة)
a ** b  # Exponentiation (أسس)
```

---

## 📝 2. Assignment Operators Shorthand
```python
x = 10   # Assignment
x += 5   # Equivalent to: x = x + 5
x -= 3   # Equivalent to: x = x - 3
x *= 2   # Equivalent to: x = x * 2
x /= 4   # Equivalent to: x = x / 4
x //= 2  # Equivalent to: x = x // 2
x %= 3   # Equivalent to: x = x % 3
x **= 2  # Equivalent to: x = x ** 2
```

---

## ⚖️ 3. Comparison Operators (Returns True / False)
```python
==   # Equal to (يساوي)
!=   # Not Equal to (لا يساوي)
>    # Greater Than (أكبر من)
<    # Less Than (أصغر من)
>=   # Greater Than or Equal (أكبر من أو يساوي)
<=   # Less Than or Equal (أصغر من أو يساوي)
```

> 🚨 **Critical Rule**: `=` assigns a value. `==` compares two values!

---

## 🔀 4. Logical Operators & Truth Table
- **`and`**: Returns `True` ONLY if ALL conditions are `True`.
- **`or`**: Returns `True` if AT LEAST ONE condition is `True`.
- **`not`**: Reverses the boolean value.

```text
True and True   -> True       True or False   -> True
True and False  -> False      False or False  -> False
not True        -> False      not False       -> True
```

---

## 🚦 5. Decision Making Syntax

### Simple `if`:
```python
if condition:
    # Code block (Indented 4 spaces)
```

### `if-else`:
```python
if condition:
    # Executes when True
else:
    # Executes when False
```

### `if-elif-else`:
```python
if condition_1:
    # Block 1
elif condition_2:
    # Block 2
else:
    # Fallback block
```

### Ternary Operator (Conditional Expression):
```python
variable = value_if_true if condition else value_if_false
```

---

## 🛡️ 6. Quick Validation Snippet
```python
age = int(input("Enter age: "))
if age < 0 or age > 120:
    print("Invalid age!")
else:
    print("Valid age!")
```

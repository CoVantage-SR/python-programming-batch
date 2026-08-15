# ==============================================================================
# Solution — Exercise 01: Arithmetic Calculator
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

num1 = int(input("Enter first integer: "))
# استقبال الرقم الأول وتحويله إلى integer

num2 = int(input("Enter second integer: "))
# استقبال الرقم الثاني وتحويله إلى integer

print(f"Addition ({num1} + {num2})       =", num1 + num2)
# حساب وطباعة الجمع

print(f"Subtraction ({num1} - {num2})    =", num1 - num2)
# حساب وطباعة الطرح

print(f"Multiplication ({num1} * {num2}) =", num1 * num2)
# حساب وطباعة الضرب

print(f"Float Division ({num1} / {num2}) =", num1 / num2)
# حساب وطباعة القسمة العادية

print(f"Floor Division ({num1} // {num2})=", num1 // num2)
# حساب وطباعة القسمة الصحيحة

print(f"Modulus ({num1} % {num2})       =", num1 % num2)
# حساب وطباعة باقي القسمة

print(f"Exponent ({num1} ** {num2})      =", num1 ** num2)
# حساب وطباعة الأس

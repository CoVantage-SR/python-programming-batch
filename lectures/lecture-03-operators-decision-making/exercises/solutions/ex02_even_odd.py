# ==============================================================================
# Solution — Exercise 02: Even or Odd Number Checker
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

number = int(input("Enter an integer number: "))
# قراءة عدد صحيح من المستخدم

if number % 2 == 0:
    # فحص باقي قسمة الرقم على 2: إذا كان 0 فالرقم زوجي
    print(f"The number {number} is Even (زوجي).")
    # طباعة أن الرقم زوجي

else:
    # إذا لم يكن باقي القسمة 0 فالرقم فردي
    print(f"The number {number} is Odd (فردي).")
    # طباعة أن الرقم فردي

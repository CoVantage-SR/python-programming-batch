# ==============================================================================
# Solution — Exercise 04: Age Classification System
# Instructor: Ibrahim El Shishtawy
# Course: Python Programming Course
# ==============================================================================

age = int(input("Enter your age: "))
# قراءة العمر وتحويله إلى integer

if age < 0:
    # التحقق من الأرقام السالبة
    print("Invalid Age!")
    # طباعة عمر غير صحيح

elif age < 13:
    # السن أقل من 13
    print("Category: Child (طفل)")
    # تصنيف طفل

elif age <= 19:
    # السن بين 13 و 19
    print("Category: Teenager (مراهق)")
    # تصنيف مراهق

elif age <= 59:
    # السن بين 20 و 59
    print("Category: Adult (بالغ)")
    # تصنيف بالغ

else:
    # السن 60 فما فوق
    print("Category: Senior Citizen (كبير السن)")
    # تصنيف كبار السن

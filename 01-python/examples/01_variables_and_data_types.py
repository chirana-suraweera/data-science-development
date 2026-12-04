
# Python Variables and Data Types
# Demonstrates fundamental Python concepts.

# 1. Variables
student_name = "Amal"
student_age = 22
student_marks = 85.5
is_passed = True

# 2. Display values
print("Student Information")
print("-------------------")
print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Passed:", is_passed)

# 3. Check data types
print("\nData Types")
print("----------")
print(type(student_name))
print(type(student_age))
print(type(student_marks))
print(type(is_passed))

# 4. Type conversion
age_text = "22"
age_number = int(age_text)

marks_text = "85.5"
marks_number = float(marks_text)

print("\nType Conversion")
print("---------------")
print(age_number + 1)
print(marks_number + 5)

# 5. Basic calculations
total_marks = 450
number_of_subjects = 5

average_marks = total_marks / number_of_subjects

print("\nAcademic Performance")
print("--------------------")
print("Average marks:", average_marks)

# 6. String formatting
print(
    f"{student_name} is {student_age} years old "
    f"and scored {student_marks} marks."
)

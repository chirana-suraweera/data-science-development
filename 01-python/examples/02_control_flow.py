
# Python Control Flow
# Demonstrates conditions, loops, and decision-making.

# 1. If, elif, and else
marks = 78

if marks >= 75:
    grade = "A"
elif marks >= 65:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Grade:", grade)


# 2. Nested conditions
age = 22
has_student_id = True

if age >= 18:
    if has_student_id:
        print("Student access granted.")
    else:
        print("Student ID required.")
else:
    print("Access denied.")


# 3. For loop
print("\nStudent Marks:")

student_marks = [85, 72, 90, 65, 88]

for mark in student_marks:
    print(mark)


# 4. Using range()
print("\nNumbers from 1 to 5:")

for number in range(1, 6):
    print(number)


# 5. While loop
count = 1

print("\nWhile Loop:")

while count <= 5:
    print(count)
    count += 1


# 6. Break
print("\nBreak Example:")

for number in range(1, 10):
    if number == 5:
        break

    print(number)


# 7. Continue
print("\nContinue Example:")

for number in range(1, 6):
    if number == 3:
        continue

    print(number)


# 8. Calculate average using a loop
total = 0

for mark in student_marks:
    total += mark

average = total / len(student_marks)

print("\nClass Performance")
print("Average marks:", average)

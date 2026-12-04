# Python Master Notes — Chapter 01: Python Fundamentals

## 1. Introduction to Python

Python is a high-level, interpreted, general-purpose programming language. It is popular because its syntax is simple, readable, and beginner-friendly.

### Common applications of Python

- Data Science and Data Analysis
- Artificial Intelligence and Machine Learning
- Web Development
- Automation and Scripting
- Scientific Computing
- Software Development

### Popular Python libraries ---

| Library | Main Purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| TensorFlow | Deep Learning |
| PyTorch | Deep Learning |

---

## 2. Printing Output

The `print()` function displays information in the output.

```python
print("Hello, World!")
print(100)
print(10 + 20)
```

**Output:**

```text
Hello, World!
100
30
```

We can print multiple values:

```python
name = "Alex"
age = 22

print(name, age)
```

---

## 3. Variables

A variable is a named location used to store data.

```python
name = "Alex"
age = 22
height = 1.75
is_student = True
```

Python automatically determines the data type of a variable. This is called **dynamic typing**.

### Variable naming rules

1. Variable names can contain letters, numbers, and underscores.
2. They cannot start with a number.
3. They cannot contain spaces.
4. Python keywords cannot be used as variable names.
5. Variable names are case-sensitive.

**Valid examples:**

```python
student_name = "Alex"
age = 22
total_marks = 85
```

**Invalid examples:**

```python
2name = "Alex"       # Cannot start with a number
student name = "Alex" # Cannot contain spaces
```

### Good naming practices

Use meaningful variable names.

```python
student_age = 22
total_sales = 50000
average_marks = 78.5
```

Avoid unclear names:

```python
x = 22
a = 50000
```

---

## 4. Python Data Types

A data type determines what kind of value a variable stores.

### 4.1 Integer (`int`)

Stores whole numbers without decimal points.

```python
age = 22
number_of_students = 100
temperature = -5
```

### 4.2 Float (`float`)

Stores numbers containing decimal points.

```python
height = 1.75
price = 250.50
average = 85.6
```

### 4.3 String (`str`)

Stores text or sequences of characters.

```python
name = "Alex"
university = "SLIIT"
message = "Welcome to Python"
```

Strings can use single or double quotation marks.

### 4.4 Boolean (`bool`)

Stores one of two logical values:

- `True`
- `False`

```python
is_student = True
is_logged_in = False
```

### 4.5 Other important data types

| Data Type | Description | Example |
|---|---|---|
| `list` | Ordered, changeable collection | `[10, 20, 30]` |
| `tuple` | Ordered, unchangeable collection | `(10, 20, 30)` |
| `dict` | Key-value collection | `{"name": "Alex"}` |
| `set` | Collection of unique values | `{10, 20, 30}` |

### Checking data types

Use the `type()` function.

```python
age = 22
height = 1.75
name = "Alex"

print(type(age))
print(type(height))
print(type(name))
```

**Output:**

```text
<class 'int'>
<class 'float'>
<class 'str'>
```

---

## 5. Type Conversion

Type conversion means changing a value from one data type into another.

Common conversion functions:

| Function | Conversion |
|---|---|
| `int()` | Converts to integer |
| `float()` | Converts to float |
| `str()` | Converts to string |
| `bool()` | Converts to Boolean |

### Examples

```python
age = "22"

age = int(age)

print(age)
print(type(age))
```

**Output:**

```text
22
<class 'int'>
```

Another example:

```python
price = 250

price = float(price)

print(price)
```

**Output:**

```text
250.0
```

### Important: Invalid conversions

Not every value can be converted successfully.

```python
number = int("hello")
```

This produces a `ValueError` because `"hello"` cannot be converted into an integer.

---

## 6. User Input

The `input()` function allows users to enter information while a program is running.

```python
name = input("Enter your name: ")

print("Hello", name)
```

### Important: Input returns a string

Even when the user enters a number, `input()` returns a string.

Example:

```python
age = input("Enter your age: ")

print(type(age))
```

If the user enters `22`, the output is:

```text
<class 'str'>
```

To perform mathematical operations, convert the input into the required numerical type.

```python
age = int(input("Enter your age: "))

print(age + 5)
```

If the user enters `22`, the output is:

```text
27
```

### Example: Getting student information

```python
name = input("Enter student name: ")
age = int(input("Enter student age: "))
gpa = float(input("Enter GPA: "))

print("Student Name:", name)
print("Student Age:", age)
print("Student GPA:", gpa)
```

---

## 7. Comments

Comments are notes written inside code to explain its purpose. Python ignores comments during execution.

### Single-line comments

Use the `#` symbol.

```python
# Store student information
name = "Alex"

# Store student age
age = 22
```

### Why comments are useful

- Explain complex logic.
- Improve code readability.
- Help developers understand code.
- Make future maintenance easier.

---

## 8. Practical Example: Student Information Program

This program combines variables, data types, input, type conversion, and output.

```python
# Get student information
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in metres: "))
is_student = True

# Display student information
print("\n--- Student Information ---")
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
```

### Concepts used

- `input()` — receives information from the user.
- `int()` — converts age into an integer.
- `float()` — converts height into a decimal number.
- Variables — store the information.
- `print()` — displays the results.

---

## 9. Common Beginner Mistakes

| Mistake | Explanation |
|---|---|
| Forgetting quotation marks | Text values require quotation marks |
| Incorrect variable names | Variable naming rules must be followed |
| Adding strings and integers | Convert values when numerical operations are required |
| Forgetting type conversion | `input()` returns a string |
| Incorrect indentation | Python uses indentation to organize code blocks |
| Using `=` instead of `==` | `=` assigns a value; `==` compares values |

Example:

```python
age = 22       # Assignment
age == 22      # Comparison
```

---

## 10. Connection to Data Science

Python fundamentals are essential for Data Science.

Consider a simple dataset containing student marks:

```python
student_1 = 75
student_2 = 85
student_3 = 90

average = (student_1 + student_2 + student_3) / 3

print("Average Marks:", average)
```

**Output:**

```text
Average Marks: 83.33333333333333
```

In real Data Science projects, we work with thousands or millions of values. The same fundamental concepts are used with libraries such as NumPy and Pandas.

---

## 11. Chapter Summary

In this chapter, we covered:

- What Python is and where it is used.
- Printing output using `print()`.
- Variables and naming conventions.
- Python data types.
- Checking data types using `type()`.
- Type conversion.
- Receiving user input.
- Comments.
- A practical student information program.
- Common beginner mistakes.
- The connection between Python fundamentals and Data Science.

### Key concepts to remember

1. Python is dynamically typed.
2. Variables store data.
3. `int` represents whole numbers.
4. `float` represents decimal numbers.
5. `str` represents text.
6. `bool` represents `True` or `False`.
7. `input()` returns a string.
8. Type conversion allows us to change data types.
9. `type()` identifies the data type of a value.

---

**Chapter Status:** Learning Notes — Chapter 01

**Next Chapter:** Control Flow — Conditional Statements and Loops

# Python Master Notes — Chapter 02: Control Flow

## 1. Introduction to Control Flow

Control flow determines the order in which instructions are executed in a Python program.

Normally, Python executes instructions from top to bottom. However, control flow statements allow a program to make decisions and repeat instructions.

### Main control flow structures

1. Conditional statements
2. Loops
3. Loop control statements

These structures are essential for developing logical solutions to programming problems.

---

# 2. Conditional Statements

Conditional statements allow a program to make decisions based on whether a condition is `True` or `False`.

Python provides three main conditional statements:

- `if`
- `elif`
- `else`

## 2.1 The `if` Statement

The `if` statement executes a block of code only when a specified condition is true.

### Syntax

```python
if condition:
    statement
```

### Example

```python
marks = 85

if marks >= 75:
    print("A Grade")
```

**Output:**

```text
A Grade
```

### Explanation

1. The variable `marks` stores the value `85`.
2. Python checks whether `marks >= 75`.
3. The condition evaluates to `True`.
4. Therefore, the indented statement executes.

If the condition is false, Python skips the block.

---

## 2.2 The `if-else` Statement

The `else` statement provides an alternative block of code when the `if` condition is false.

### Syntax

```python
if condition:
    statement_1
else:
    statement_2
```

### Example

```python
marks = 40

if marks >= 50:
    print("Pass")
else:
    print("Fail")
```

**Output:**

```text
Fail
```

### Explanation

- Python checks whether marks are greater than or equal to 50.
- The condition is false.
- Therefore, the `else` block executes.

---

## 2.3 The `if-elif-else` Statement

The `elif` statement means "else if".

It allows us to check multiple conditions in sequence.

### Syntax

```python
if condition_1:
    statement_1
elif condition_2:
    statement_2
elif condition_3:
    statement_3
else:
    default_statement
```

### Example: Student Grading System

```python
marks = 72

if marks >= 75:
    print("A Grade")
elif marks >= 65:
    print("B Grade")
elif marks >= 50:
    print("C Grade")
else:
    print("Fail")
```

**Output:**

```text
B Grade
```

### How Python evaluates the conditions

1. Checks whether marks are at least 75.
2. If false, checks whether marks are at least 65.
3. The second condition is true.
4. Prints `B Grade`.
5. Skips the remaining conditions.

**Important:** Python evaluates conditions from top to bottom and executes only the first matching block.

---

## 2.4 Nested Conditional Statements

A nested conditional is a conditional statement placed inside another conditional statement.

### Example

```python
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Access Granted")
    else:
        print("ID Required")
else:
    print("Access Denied")
```

**Output:**

```text
Access Granted
```

### Explanation

- First, Python checks whether the age is at least 18.
- Then it checks whether the person has an ID.
- Both conditions are satisfied.
- Access is granted.

Nested conditions are useful when a decision depends on multiple levels of logic.

---

# 3. Comparison Operators

Comparison operators compare two values and return a Boolean result: `True` or `False`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal to | `5 == 5` | True |
| `!=` | Not equal to | `5 != 3` | True |
| `>` | Greater than | `8 > 5` | True |
| `<` | Less than | `3 < 5` | True |
| `>=` | Greater than or equal to | `5 >= 5` | True |
| `<=` | Less than or equal to | `3 <= 5` | True |

### Example

```python
age = 21

print(age >= 18)
print(age == 21)
print(age < 18)
```

**Output:**

```text
True
True
False
```

### Difference between `=` and `==`

These operators have different purposes.

**Assignment operator (`=`):**

Assigns a value to a variable.

```python
age = 21
```

**Equality operator (`==`):**

Checks whether two values are equal.

```python
age == 21
```

---

# 4. Logical Operators

Logical operators combine multiple conditions or reverse a Boolean value.

Python provides three main logical operators:

- `and`
- `or`
- `not`

## 4.1 AND Operator

The `and` operator returns `True` only when both conditions are true.

| Condition 1 | Condition 2 | Result |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

### Example

```python
age = 22
has_id = True

if age >= 18 and has_id:
    print("Access Granted")
```

Both conditions must be true for access to be granted.

## 4.2 OR Operator

The `or` operator returns `True` when at least one condition is true.

| Condition 1 | Condition 2 | Result |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

### Example

```python
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No Classes Today")
```

Only one condition needs to be true.

## 4.3 NOT Operator

The `not` operator reverses a Boolean value.

| Condition | Result |
|---|---|
| True | False |
| False | True |

### Example

```python
is_raining = False

if not is_raining:
    print("You can go outside")
```

Since `is_raining` is false, `not is_raining` becomes true.

---

# 5. Loops

Loops allow us to execute a block of code repeatedly.

They are useful when we need to perform the same operation multiple times.

Python provides two main types of loops:

1. `for` loop
2. `while` loop

---

## 5.1 The `for` Loop

A `for` loop iterates over the items in a sequence or other iterable object.

It is commonly used when we want to process a collection of values or repeat an operation a known number of times.

### Syntax

```python
for variable in sequence:
    statements
```

### Example 1: Iterating through a list

```python
students = ["Alex", "John", "Sarah"]

for student in students:
    print(student)
```

**Output:**

```text
Alex
John
Sarah
```

### Explanation

1. Python takes the first item from the list.
2. Stores it in the variable `student`.
3. Executes the indented code.
4. Repeats the process for the remaining items.
5. Stops when all items have been processed.

### Example 2: Using `range()`

The `range()` function generates a sequence of integers.

```python
for i in range(5):
    print(i)
```

**Output:**

```text
0
1
2
3
4
```

The value `5` is excluded.

### Understanding `range()`

Python supports three common forms:

**Form 1: `range(stop)`**

```python
for i in range(5):
    print(i)
```

Generates:

```text
0, 1, 2, 3, 4
```

**Form 2: `range(start, stop)`**

```python
for i in range(2, 6):
    print(i)
```

Generates:

```text
2, 3, 4, 5
```

**Form 3: `range(start, stop, step)`**

```python
for i in range(2, 11, 2):
    print(i)
```

Generates:

```text
2, 4, 6, 8, 10
```

The `step` determines how much the value increases or decreases each time.

### Example 3: Calculating a total

```python
total = 0

for number in range(1, 6):
    total = total + number

print("Total:", total)
```

**Output:**

```text
Total: 15
```

The loop calculates:

```text
1 + 2 + 3 + 4 + 5 = 15
```

---

## 5.2 The `while` Loop

A `while` loop repeatedly executes a block of code as long as its condition remains true.

It is useful when the number of repetitions is not known in advance.

### Syntax

```python
while condition:
    statements
```

### Example

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

**Output:**

```text
1
2
3
4
5
```

### Explanation

1. `count` starts at 1.
2. Python checks whether `count <= 5`.
3. If true, it prints the current value.
4. `count += 1` increases the value by one.
5. The condition is checked again.
6. The loop stops when the condition becomes false.

### Understanding `count += 1`

This is a shorthand for:

```python
count = count + 1
```

Both statements increase the variable by one.

### Important: Infinite Loops

An infinite loop occurs when a loop condition never becomes false.

Example:

```python
count = 1

while count <= 5:
    print(count)
```

The value of `count` never changes, so the condition always remains true.

**To avoid infinite loops:** Ensure that the loop has a way to reach its stopping condition.

---

## 5.3 Difference Between `for` and `while` Loops

| Feature | `for` Loop | `while` Loop |
|---|---|---|
| Main purpose | Iterating over sequences | Repeating while a condition is true |
| Typical use | Known sequence or collection | Condition-based repetition |
| Termination | Usually ends when iteration finishes | Ends when condition becomes false |
| Common example | Processing dataset rows | Waiting for valid input |

### Example comparison

Using a `for` loop:

```python
for i in range(5):
    print(i)
```

Using a `while` loop:

```python
i = 0

while i < 5:
    print(i)
    i += 1
```

Both produce:

```text
0
1
2
3
4
```

---

# 6. Loop Control Statements

Python provides special statements that change the normal execution of loops.

The three important statements are:

- `break`
- `continue`
- `pass`

## 6.1 The `break` Statement

The `break` statement immediately terminates the nearest enclosing loop.

### Example

```python
for i in range(1, 10):
    if i == 5:
        break

    print(i)
```

**Output:**

```text
1
2
3
4
```

When `i` becomes 5, the loop terminates.

## 6.2 The `continue` Statement

The `continue` statement skips the remaining statements in the current iteration and moves to the next iteration.

### Example

```python
for i in range(1, 6):
    if i == 3:
        continue

    print(i)
```

**Output:**

```text
1
2
4
5
```

The value 3 is skipped, but the loop continues.

## 6.3 The `pass` Statement

The `pass` statement does nothing.

It is used as a placeholder when Python syntax requires a statement, but the code has not been implemented yet.

### Example

```python
for i in range(5):
    pass
```

This loop executes without performing any operation.

### Difference between `break`, `continue`, and `pass`

| Statement | Purpose |
|---|---|
| `break` | Terminates the loop |
| `continue` | Skips the current iteration |
| `pass` | Does nothing; acts as a placeholder |

---

# 7. Nested Loops

A nested loop is a loop placed inside another loop.

The inner loop executes completely for every iteration of the outer loop.

### Example

```python
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)
```

**Output:**

```text
1 1
1 2
2 1
2 2
3 1
3 2
```

### Explanation

- The outer loop controls `i`.
- The inner loop controls `j`.
- For every value of `i`, the inner loop runs through all its values.

### Practical example: Multiplication table

```python
number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
```

**Output:**

```text
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50
```

---

# 8. Practical Programming Examples

## 8.1 Student Grading System

```python
marks = int(input("Enter marks: "))

if marks >= 75:
    print("Grade A")
elif marks >= 65:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
```

Concepts used:

- User input
- Type conversion
- Conditional statements
- Comparison operators

## 8.2 Even and Odd Number Checker

A number is even if it is divisible by 2 with a remainder of zero.

The modulo operator `%` returns the remainder of division.

```python
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
```

Example:

```text
10 % 2 = 0
7 % 2 = 1
```

## 8.3 Sum of Numbers

```python
total = 0

for i in range(1, 11):
    total += i

print("Sum:", total)
```

**Output:**

```text
Sum: 55
```

## 8.4 Password Validation

```python
correct_password = "python123"

password = input("Enter password: ")

if password == correct_password:
    print("Login Successful")
else:
    print("Incorrect Password")
```

This demonstrates how conditional statements can be used in simple authentication logic. Real applications should not store passwords in plain text.

## 8.5 Finding the Largest Number

```python
a = 25
b = 40
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)
```

**Output:**

```text
Largest: 40
```

---

# 9. Common Beginner Mistakes

| Mistake | Explanation |
|---|---|
| Incorrect indentation | Python uses indentation to identify code blocks |
| Using `=` instead of `==` | Assignment and comparison are different operations |
| Incorrect condition order | Earlier conditions may prevent later conditions from being checked |
| Forgetting to update a counter | Can create an infinite `while` loop |
| Incorrect `range()` limits | The stop value is excluded |
| Misusing `break` | It terminates the nearest enclosing loop |
| Misusing `continue` | It skips the rest of the current iteration |
| Forgetting colons | Conditional and loop statements require `:` |

---

# 10. Connection to Data Science

Control flow is important when processing, cleaning, and analysing data.

## 10.1 Filtering Values

```python
marks = [45, 78, 90, 32, 65, 88]

for mark in marks:
    if mark >= 50:
        print(mark)
```

**Output:**

```text
78
90
65
88
```

This demonstrates how conditions can be used to select values from a collection.

## 10.2 Classifying Data

```python
temperatures = [18, 25, 32, 15, 28]

for temperature in temperatures:

    if temperature >= 30:
        print(temperature, "Hot")

    elif temperature >= 20:
        print(temperature, "Moderate")

    else:
        print(temperature, "Cold")
```

This demonstrates how values can be classified into categories.

## 10.3 Why This Matters

In Data Science, control flow is used for:

- Filtering records.
- Checking missing or invalid values.
- Applying business rules.
- Categorising observations.
- Automating repetitive data-processing tasks.
- Implementing algorithms.

Libraries such as Pandas and NumPy provide more efficient ways to perform many data operations, but understanding control flow helps us understand the logic behind those operations.

---

# 11. Chapter Summary

In this chapter, we studied:

### Conditional Statements
- `if`
- `if-else`
- `if-elif-else`
- Nested conditions

### Operators
- Comparison operators
- Logical operators
- Assignment versus equality

### Loops
- `for` loop
- `while` loop
- `range()` function
- Nested loops

### Loop Control
- `break`
- `continue`
- `pass`

### Practical Applications
- Student grading system
- Even and odd number checker
- Sum calculation
- Password validation
- Finding the largest number
- Filtering and classifying data

---

# 12. Important Concepts to Remember

1. Conditional statements allow programs to make decisions.
2. `if` executes code when a condition is true.
3. `elif` checks another condition when previous conditions are false.
4. `else` handles the remaining case.
5. Comparison operators return Boolean results.
6. `and` requires all conditions to be true.
7. `or` requires at least one condition to be true.
8. `not` reverses a Boolean result.
9. `for` loops iterate over sequences and other iterable objects.
10. `while` loops execute while a condition remains true.
11. `range()` generates a sequence of integers.
12. `break` terminates a loop.
13. `continue` skips the current iteration.
14. `pass` acts as a placeholder.

---

**Chapter Status:** Learning Notes — Chapter 02

**Next Chapter:** Python Data Structures — Lists, Tuples, Dictionaries, and Sets

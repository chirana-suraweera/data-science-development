# Python Master Notes — Chapter 04: Functions and Modules

## 1. Introduction to Functions

A function is a reusable block of code designed to perform a specific task.

Functions help us:
- Avoid repeating code.
- Organise programs into smaller components.
- Improve readability and maintainability.
- Make testing and debugging easier.
- Build modular applications.

### Why use functions?

Without functions:

```python
print("Welcome to Python")
print("Welcome to Python")
print("Welcome to Python")
```

Using a function:

```python
def welcome():
    print("Welcome to Python")

welcome()
welcome()
welcome()
```

The function is defined once and can be called multiple times.

---

## 2. Defining and Calling Functions

Python uses the `def` keyword to define a function.

### Syntax

```python
def function_name():
    statements
```

### Example

```python
def greet():
    print("Hello, World!")

greet()
```

**Output:**

```text
Hello, World!
```

### Explanation

1. `def` indicates that a function is being defined.
2. `greet` is the function name.
3. Parentheses contain optional parameters.
4. The colon starts the function body.
5. Indented statements belong to the function.
6. `greet()` calls and executes the function.

**Important:** Defining a function does not execute it. The function must be called.

---

## 3. Parameters and Arguments

Parameters and arguments allow functions to receive data.

### 3.1 Parameters

Parameters are variables specified in a function definition.

```python
def greet(name):
    print("Hello", name)
```

Here, `name` is a parameter.

### 3.2 Arguments

Arguments are actual values passed when calling a function.

```python
greet("Alex")
```

Here, `"Alex"` is an argument.

**Output:**

```text
Hello Alex
```

### 3.3 Multiple Parameters

```python
def student_info(name, age):
    print("Name:", name)
    print("Age:", age)

student_info("Alex", 22)
```

**Output:**

```text
Name: Alex
Age: 22
```

### 3.4 Positional Arguments

Arguments are assigned to parameters based on their position.

```python
def calculate_area(length, width):
    print(length * width)

calculate_area(10, 5)
```

Output:

```text
50
```

The first argument is assigned to `length` and the second to `width`.

### 3.5 Keyword Arguments

Arguments can be passed using parameter names.

```python
def student_info(name, age):
    print(name, age)

student_info(age=22, name="Alex")
```

Output:

```text
Alex 22
```

Keyword arguments allow values to be supplied in a different order.

### 3.6 Default Parameters

A default parameter has a predefined value that is used when no argument is provided.

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Alex")
```

Output:

```text
Hello Student
Hello Alex
```

### Important rule

Parameters with default values should generally appear after parameters without default values.

Correct:

```python
def student(name, age=20):
    print(name, age)
```

Incorrect:

```python
def student(age=20, name):
    print(name, age)
```

---

## 4. Return Values

The `return` statement sends a result back from a function.

### Example

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

### Difference between `print()` and `return`

`print()` displays information on the screen.

`return` sends a value back to the part of the program that called the function.

Example:

```python
def add(a, b):
    print(a + b)

result = add(10, 20)

print(result)
```

Output:

```text
30
None
```

The function displays `30`, but does not return it. Therefore, `result` receives `None`.

### Returning Multiple Values

Python functions can return multiple values.

```python
def calculate(a, b):
    total = a + b
    difference = a - b

    return total, difference

result = calculate(20, 10)

print(result)
```

Output:

```text
(30, 10)
```

The values are returned together as a tuple.

They can also be unpacked:

```python
total, difference = calculate(20, 10)

print(total)
print(difference)
```

---

## 5. Variable Scope

Scope determines where a variable can be accessed in a program.

Two important types are:

1. Local scope
2. Global scope

### 5.1 Local Variables

A local variable is created inside a function and is normally accessible only within that function.

```python
def calculate():
    number = 10
    print(number)

calculate()
```

Output:

```text
10
```

Trying to access `number` outside the function produces a `NameError`.

### 5.2 Global Variables

A global variable is defined outside functions and can be accessed throughout the module.

```python
name = "Alex"

def greet():
    print(name)

greet()
```

Output:

```text
Alex
```

### 5.3 The `global` Keyword

The `global` keyword allows a function to reassign a global variable.

```python
count = 0

def update_count():
    global count
    count = 10

update_count()

print(count)
```

Output:

```text
10
```

**Best practice:** Prefer passing values through parameters and returning results instead of modifying global variables unnecessarily.

### 5.4 The `nonlocal` Keyword

The `nonlocal` keyword allows a nested function to modify a variable from its nearest enclosing function scope.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    print(count)

outer()
```

Output:

```text
1
```

---

## 6. Variable-Length Arguments

Python allows functions to receive a variable number of arguments.

### 6.1 `*args`

`*args` collects extra positional arguments into a tuple.

```python
def add_numbers(*args):
    total = sum(args)
    return total

print(add_numbers(10, 20))
print(add_numbers(10, 20, 30, 40))
```

Output:

```text
30
100
```

### 6.2 `**kwargs`

`**kwargs` collects extra keyword arguments into a dictionary.

```python
def student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_info(name="Alex", age=22, gpa=3.8)
```

Output:

```text
name : Alex
age : 22
gpa : 3.8
```

### Difference between `*args` and `**kwargs`

| Feature | `*args` | `**kwargs` |
|---|---|---|
| Purpose | Variable positional arguments | Variable keyword arguments |
| Collection type | Tuple | Dictionary |
| Example | `func(10, 20)` | `func(name="Alex")` |

---

## 7. Lambda Functions

A lambda function is a small anonymous function defined using the `lambda` keyword.

It can contain only a single expression.

### Syntax

```python
lambda arguments: expression
```

### Example

```python
square = lambda x: x ** 2

print(square(5))
```

Output:

```text
25
```

Equivalent regular function:

```python
def square(x):
    return x ** 2
```

### Multiple Arguments

```python
add = lambda a, b: a + b

print(add(10, 20))
```

Output:

```text
30
```

### Using Lambda with `sorted()`

```python
students = [
    {"name": "Alex", "marks": 85},
    {"name": "John", "marks": 70},
    {"name": "Sarah", "marks": 95}
]

sorted_students = sorted(
    students,
    key=lambda student: student["marks"]
)

print(sorted_students)
```

The `key` function determines the value used for sorting.

**Best practice:** Use regular functions for complex logic. Lambda functions are most useful for short expressions.

---

## 8. Recursion

Recursion occurs when a function calls itself.

A recursive function needs:

1. A base case that stops recursion.
2. A recursive case that reduces the problem.

### Example: Factorial

The factorial of a positive integer is the product of all positive integers up to that number.

\[
n! = n \times (n-1) \times \cdots \times 1
\]

Also:

\[
0! = 1
\]

Python implementation:

```python
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(5))
```

Output:

```text
120
```

### How recursion works

```text
factorial(5)
    5 * factorial(4)
        4 * factorial(3)
            3 * factorial(2)
                2 * factorial(1)
                    1 * factorial(0)
                        1
```

The function reaches the base case and then returns the results through the previous calls.

### Important considerations

- Missing base cases can cause infinite recursion.
- Python limits recursion depth.
- Recursive solutions can use additional memory because function calls are stored on the call stack.
- Some recursive problems are more efficiently solved using iteration.

---

## 9. Built-in Functions

Python provides many built-in functions that can be used without importing additional modules.

| Function | Purpose |
|---|---|
| `print()` | Displays output |
| `input()` | Receives user input |
| `len()` | Returns the length |
| `type()` | Identifies data type |
| `int()` | Converts to integer |
| `float()` | Converts to float |
| `str()` | Converts to string |
| `sum()` | Calculates the total |
| `min()` | Returns the smallest value |
| `max()` | Returns the largest value |
| `sorted()` | Returns a sorted list |
| `range()` | Generates an integer sequence |
| `abs()` | Returns absolute value |
| `round()` | Rounds a number |
| `enumerate()` | Provides index-value pairs |
| `zip()` | Combines iterables |
| `any()` | Checks whether any element is true |
| `all()` | Checks whether all elements are true |

### Example

```python
marks = [75, 85, 90, 65]

print("Total:", sum(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))
print("Count:", len(marks))
print("Average:", sum(marks) / len(marks))
```

---

# 10. Modules

A module is a Python file containing reusable code, such as functions, variables, and classes.

Modules help organise programs and reuse functionality.

### 10.1 Importing a Module

Python uses the `import` keyword.

```python
import math

print(math.sqrt(25))
print(math.pi)
```

Output:

```text
5.0
3.141592653589793
```

### 10.2 Importing Specific Functions

```python
from math import sqrt

print(sqrt(36))
```

Output:

```text
6.0
```

### 10.3 Using Aliases

An alias provides an alternative name for a module or imported function.

```python
import math as m

print(m.sqrt(49))
```

Output:

```text
7.0
```

### 10.4 Importing Multiple Functions

```python
from math import sqrt, pow

print(sqrt(64))
print(pow(2, 3))
```

### 10.5 Avoiding Wildcard Imports

Although Python supports:

```python
from math import *
```

It is generally better to import specific functions or use the module name.

This makes code easier to understand and reduces naming conflicts.

---

# 11. Creating Your Own Modules

We can create custom modules by writing Python code in separate `.py` files.

Suppose we create two files:

```text
project/
    main.py
    calculator.py
```

### calculator.py

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b
```

### main.py

```python
import calculator

print(calculator.add(10, 20))
print(calculator.subtract(20, 5))
print(calculator.multiply(5, 4))
```

Output:

```text
30
15
20
```

The functions are defined in `calculator.py` and reused in `main.py`.

---

## 12. The `if __name__ == "__main__"` Statement

Python provides a special variable called `__name__`.

When a Python file is executed directly, its `__name__` value is `"__main__"`.

When the file is imported as a module, its `__name__` is normally the module's name.

This allows us to separate reusable code from code intended to run directly.

### Example: calculator.py

```python
def add(a, b):
    return a + b

if __name__ == "__main__":
    print(add(10, 20))
```

When running `calculator.py` directly, it prints:

```text
30
```

When importing `calculator` from another file, the function becomes available without automatically executing the guarded print statement.

**Why is this useful?**

- Prevents unwanted execution during imports.
- Keeps modules reusable.
- Separates application entry points from reusable functions.
- Makes testing easier.

---

# 13. Packages

A package is a way of organising related Python modules into a directory structure.

Example:

```text
my_project/
    main.py
    utilities/
        __init__.py
        calculator.py
        statistics.py
```

The `utilities` directory is a package in this example.

### Importing from a Package

```python
from utilities.calculator import add

print(add(10, 20))
```

Output:

```text
30
```

An `__init__.py` file is commonly used to mark a directory as a regular Python package and can contain package initialisation code. Modern Python also supports namespace packages without it.

---

# 14. Installing External Packages with pip

Python includes a standard library, but many useful libraries are developed separately.

`pip` is the standard package installer commonly used to install Python packages.

### Installing a Package

```bash
pip install numpy
```

### Installing Multiple Packages

```bash
pip install numpy pandas matplotlib
```

### Checking Installed Packages

```bash
pip list
```

### Displaying Package Information

```bash
pip show numpy
```

### Uninstalling a Package

```bash
pip uninstall numpy
```

### Example: Importing NumPy

```python
import numpy as np

numbers = np.array([10, 20, 30, 40])

print(numbers)
print(np.mean(numbers))
```

Output:

```text
[10 20 30 40]
25.0
```

---

# 15. Virtual Environments

A virtual environment is an isolated Python environment for a particular project.

It helps prevent dependency conflicts between different projects.

### Creating a Virtual Environment

```bash
python -m venv .venv
```

### Activating on Windows

Command Prompt:

```bash
.venv\Scripts\activate
```

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Activating on macOS or Linux

```bash
source .venv/bin/activate
```

### Installing Packages

```bash
pip install numpy pandas
```

### Saving Dependencies

```bash
pip freeze > requirements.txt
```

### Installing from requirements.txt

```bash
pip install -r requirements.txt
```

### Deactivating the Environment

```bash
deactivate
```

**Best practice:** Do not commit the `.venv` directory to GitHub. Add it to `.gitignore`.

---

# 16. Python Functions in Data Science

Functions are particularly important in Data Science because the same operations are often applied repeatedly to datasets.

### Example 1: Calculating Average

```python
def calculate_average(values):
    return sum(values) / len(values)

marks = [75, 80, 90, 85]

print(calculate_average(marks))
```

### Example 2: Data Classification

```python
def classify_temperature(value):

    if value >= 30:
        return "Hot"

    elif value >= 20:
        return "Moderate"

    else:
        return "Cold"

temperatures = [18, 25, 32, 15, 28]

for temperature in temperatures:
    print(temperature, classify_temperature(temperature))
```

### Example 3: Reusable Data Cleaning Function

```python
def remove_missing_values(data):
    return [value for value in data if value is not None]

measurements = [10, 20, None, 30, None, 40]

cleaned_data = remove_missing_values(measurements)

print(cleaned_data)
```

Output:

```text
[10, 20, 30, 40]
```

### Example 4: Reusable Normalisation Function

Min-max normalisation scales values to a range between 0 and 1.

\[
x_{\text{scaled}} = \frac{x-x_{\min}}{x_{\max}-x_{\min}}
\]

```python
def min_max_normalize(values):

    minimum = min(values)
    maximum = max(values)

    if maximum == minimum:
        return [0.0 for value in values]

    return [
        (value - minimum) / (maximum - minimum)
        for value in values
    ]

data = [10, 20, 30, 40, 50]

normalized = min_max_normalize(data)

print(normalized)
```

Output:

```text
[0.0, 0.25, 0.5, 0.75, 1.0]
```

This example demonstrates how a reusable function can implement a common preprocessing operation. In real projects, use appropriate libraries such as Scikit-learn for production preprocessing pipelines.

---

# 17. Common Beginner Mistakes

| Mistake | Explanation |
|---|---|
| Defining a function without calling it | The function body does not execute |
| Forgetting `return` | The function returns `None` by default |
| Confusing parameters and arguments | Parameters appear in definitions; arguments are supplied during calls |
| Incorrect indentation | Function bodies require indentation |
| Using global variables unnecessarily | Can make programs harder to maintain |
| Missing recursion base case | Can cause a `RecursionError` |
| Importing the wrong module | Can produce `ModuleNotFoundError` |
| Using wildcard imports | Can create naming conflicts |
| Installing packages globally for every project | Can create dependency conflicts |

---

# 18. Chapter Summary

In this chapter, we covered:

### Functions
- Defining and calling functions.
- Parameters and arguments.
- Positional and keyword arguments.
- Default parameters.
- Return values.
- Local and global scope.
- `*args` and `**kwargs`.
- Lambda functions.
- Recursion.

### Modules and Packages
- Built-in functions.
- Importing modules.
- Creating custom modules.
- The `__name__` variable.
- The `if __name__ == "__main__"` pattern.
- Python packages.
- Installing external packages with pip.

### Development Environment
- Virtual environments.
- Dependency management.
- `requirements.txt`.
- GitHub best practices.

### Data Science Applications
- Reusable calculations.
- Data classification.
- Data cleaning.
- Normalisation.

---

# 19. Key Takeaways

1. Functions allow code reuse.
2. `def` defines a function.
3. Parameters receive values; arguments supply values.
4. `return` sends results back to the caller.
5. Local variables belong to their function scope.
6. Global variables are defined at module level.
7. `*args` collects extra positional arguments.
8. `**kwargs` collects extra keyword arguments.
9. Lambda functions are useful for short expressions.
10. Recursive functions call themselves and need a base case.
11. Modules organise reusable Python code.
12. Packages organise related modules.
13. `pip` installs external packages.
14. Virtual environments isolate project dependencies.
15. Functions are essential for reusable Data Science workflows.

---

**Chapter Status:** Reference Notes — Chapter 04

**Next Chapter:** File Handling, Error Handling and Object-Oriented Programming

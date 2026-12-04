# Python File Handling, Exception Handling & Object-Oriented Programming

## 1. File Handling in Python

File handling allows Python programs to create, read, write, and manage files stored on a computer.

It is useful for:
- Reading datasets.
- Saving analysis results.
- Managing application records.
- Working with CSV, JSON, and text files.
- Storing model outputs and configurations.

### 1.1 Opening a File

Python uses the `open()` function.

```python
file = open("data.txt", "r")
```

Syntax:

```python
open(filename, mode)
```

Common file modes:

| Mode | Description |
|---|---|
| `r` | Read an existing file |
| `w` | Write; creates or overwrites a file |
| `a` | Append content to a file |
| `x` | Create a new file; fails if it exists |
| `b` | Binary mode |
| `t` | Text mode (default) |
| `r+` | Read and write |

### 1.2 Reading Files

```python
file = open("data.txt", "r")

content = file.read()

print(content)

file.close()
```

Useful reading methods:

```python
file.read()       # Read the entire file
file.readline()   # Read one line
file.readlines()  # Read all lines into a list
```

### 1.3 Writing Files

```python
file = open("data.txt", "w")

file.write("Python for Data Science")

file.close()
```

**Important:** Write mode (`w`) overwrites existing file content.

### 1.4 Appending to Files

```python
file = open("data.txt", "a")

file.write("\nLearning Python")

file.close()
```

Append mode adds content without deleting existing content.

### 1.5 Using the `with` Statement

The recommended approach is to use `with` when working with files.

```python
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
```

Advantages:
- Automatically closes the file.
- Reduces resource-management errors.
- Makes code cleaner and safer.

### 1.6 Working with CSV Files

CSV (Comma-Separated Values) files are commonly used to store tabular data.

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

Writing CSV files:

```python
import csv

students = [
    ["Name", "Marks"],
    ["Amal", 85],
    ["Nimal", 90]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)
```

### 1.7 Working with JSON Files

JSON (JavaScript Object Notation) is a common format for exchanging and storing structured data.

```python
import json

student = {
    "name": "Amal",
    "age": 22,
    "marks": 85
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)
```

Reading JSON:

```python
import json

with open("student.json", "r") as file:
    student = json.load(file)

print(student["name"])
```

Useful JSON functions:

| Function | Purpose |
|---|---|
| `json.dump()` | Write Python data to a JSON file |
| `json.load()` | Read JSON data from a file |
| `json.dumps()` | Convert Python data to a JSON string |
| `json.loads()` | Convert a JSON string to Python data |

---

## 2. Exception Handling

An exception is an error that occurs while a program is running.

Exception handling allows a program to respond to errors instead of terminating unexpectedly.

### 2.1 Common Exceptions

| Exception | Meaning |
|---|---|
| `ValueError` | A value has an inappropriate format |
| `TypeError` | An operation uses an incompatible type |
| `ZeroDivisionError` | Division by zero |
| `IndexError` | A sequence index is out of range |
| `KeyError` | A dictionary key does not exist |
| `FileNotFoundError` | A requested file does not exist |
| `NameError` | A variable name is not defined |
| `AttributeError` | An object does not have the requested attribute |

### 2.2 The `try` and `except` Blocks

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

- `try`: Contains code that might produce an exception.
- `except`: Handles a particular exception.

### 2.3 The `else` Block

The `else` block runs only when no exception occurs.

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    print("You entered:", number)
```

### 2.4 The `finally` Block

The `finally` block runs whether an exception occurs or not.

```python
try:
    file = open("data.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("File not found.")

finally:
    print("Operation completed.")
```

### 2.5 Raising Exceptions

The `raise` keyword allows programmers to trigger exceptions deliberately.

```python
age = -5

if age < 0:
    raise ValueError("Age cannot be negative.")
```

This is useful for input validation and enforcing application rules.

### 2.6 Custom Exceptions

Programmers can define their own exception classes.

```python
class InsufficientBalanceError(Exception):
    pass


balance = 500
withdrawal = 800

if withdrawal > balance:
    raise InsufficientBalanceError(
        "Insufficient account balance."
    )
```

Custom exceptions make application-specific errors easier to understand and manage.

### 2.7 Exception Handling Best Practices

- Catch specific exceptions instead of using a broad `except`.
- Do not silently ignore errors.
- Display meaningful error messages.
- Avoid using exceptions as normal control flow.
- Use `finally` or context managers for resource cleanup.
- Validate inputs before processing them.

---

## 3. Object-Oriented Programming (OOP)

Object-Oriented Programming is a programming paradigm that organizes code around objects containing data and behaviour.

OOP helps build reusable, modular, and maintainable software.

### 3.1 Classes and Objects

A **class** is a blueprint for creating objects.

An **object** is an instance of a class.

```python
class Student:
    pass


student1 = Student()
student2 = Student()
```

Here:
- `Student` is the class.
- `student1` and `student2` are objects.

### 3.2 Attributes and Methods

- Attributes represent an object's data.
- Methods represent an object's behaviour.

```python
class Student:

    def introduce(self):
        print("I am a student.")


student1 = Student()

student1.name = "Amal"
student1.age = 22

student1.introduce()
```

### 3.3 The Constructor: `__init__()`

The `__init__()` method initializes an object's attributes when it is created.

```python
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Amal", 22)

print(student1.name)
print(student1.age)
```

### 3.4 Understanding `self`

`self` refers to the current object.

It allows methods to access the attributes and other methods belonging to that object.

```python
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)
```

`self.name` refers to the `name` attribute of the current object.

### 3.5 The Four Main Principles of OOP

#### A. Encapsulation

Encapsulation combines data and methods within a class and controls how internal data is accessed.

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

The double underscore in `__balance` triggers name mangling. It discourages direct access but does not provide absolute privacy.

#### B. Inheritance

Inheritance allows a class to reuse and extend the functionality of another class.

```python
class Animal:

    def eat(self):
        print("Eating...")


class Dog(Animal):

    def bark(self):
        print("Barking...")


dog = Dog()

dog.eat()
dog.bark()
```

`Dog` inherits the `eat()` method from `Animal`.

#### C. Polymorphism

Polymorphism allows different objects to respond to the same method name in different ways.

```python
class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()
```

The same method call produces different behaviour depending on the object.

#### D. Abstraction

Abstraction exposes essential functionality while hiding implementation details.

Python supports abstraction through the `abc` module.

```python
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


rectangle = Rectangle(10, 5)

print(rectangle.calculate_area())
```

An abstract class cannot be instantiated while it has unimplemented abstract methods.

---

## 4. Additional OOP Concepts

### 4.1 Instance Attributes and Class Attributes

Instance attributes belong to individual objects.

Class attributes are shared through the class.

```python
class Student:

    university = "SLIIT"

    def __init__(self, name):
        self.name = name


student1 = Student("Amal")
student2 = Student("Nimal")

print(student1.university)
print(student2.university)
```

### 4.2 Instance Methods, Class Methods and Static Methods

```python
class Student:

    university = "SLIIT"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        return self.name

    # Class method
    @classmethod
    def get_university(cls):
        return cls.university

    # Static method
    @staticmethod
    def is_adult(age):
        return age >= 18
```

| Method | First parameter | Main purpose |
|---|---|---|
| Instance method | `self` | Works with object data |
| Class method | `cls` | Works with class-level data |
| Static method | None automatically | Utility operation related to the class |

### 4.3 Method Overriding

A child class can provide its own implementation of a method inherited from its parent.

```python
class Animal:

    def sound(self):
        print("Animal sound")


class Dog(Animal):

    def sound(self):
        print("Bark")


dog = Dog()
dog.sound()
```

### 4.4 The `super()` Function

`super()` allows a child class to call methods from its parent class.

```python
class Person:

    def __init__(self, name):
        self.name = name


class Student(Person):

    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id


student = Student("Amal", "IT001")

print(student.name)
print(student.student_id)
```

### 4.5 Composition

Composition means building a class using objects of other classes.

```python
class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()


car = Car()
car.start_car()
```

Composition is useful when one object contains or uses another object.

---

## 5. Working with Python in Data Science

File handling, exceptions, and OOP are useful in real-world Data Science workflows.

### File Handling

- Load datasets from files.
- Save cleaned datasets.
- Export predictions.
- Store experiment configurations.
- Read and write JSON API data.

### Exception Handling

- Handle missing files.
- Validate input datasets.
- Manage invalid numerical values.
- Handle unexpected data formats.
- Prevent application crashes.

### OOP

- Organize data-processing pipelines.
- Build reusable preprocessing components.
- Create machine-learning model classes.
- Separate responsibilities between components.
- Develop maintainable applications.

### Example: A Simple Data Processor

```python
import pandas as pd


class DataProcessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        try:
            self.data = pd.read_csv(self.file_path)
            print("Dataset loaded successfully.")

        except FileNotFoundError:
            print("Dataset file was not found.")

        except pd.errors.EmptyDataError:
            print("Dataset is empty.")

    def display_summary(self):
        if self.data is not None:
            print(self.data.head())
            print(self.data.describe())


processor = DataProcessor("students.csv")

processor.load_data()
processor.display_summary()
```

This example demonstrates how OOP and exception handling can be combined in a simple data-processing workflow.

---

## 6. Key Takeaways

| Concept | Main purpose |
|---|---|
| File handling | Read and write external data |
| CSV | Store tabular data |
| JSON | Store structured data |
| `with` | Manage resources safely |
| Exception handling | Manage runtime errors |
| `try` / `except` | Detect and handle exceptions |
| `raise` | Trigger exceptions |
| Class | Blueprint for objects |
| Object | Instance of a class |
| Encapsulation | Organize and control access to data |
| Inheritance | Reuse and extend existing classes |
| Polymorphism | Support different behaviours through common interfaces |
| Abstraction | Hide implementation details |
| Composition | Build objects using other objects |

## 7. Connection to the Data Science Career Path

These concepts provide important foundations for:

- Data-processing applications.
- Reusable data pipelines.
- Machine-learning software.
- API-based applications.
- Model deployment.
- Production-quality Python projects.

**Learning objective:** Be able to organize Python programs into reusable components, work with external data files, and handle errors reliably.

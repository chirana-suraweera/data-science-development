# Python Master Notes — Chapter 03: Data Structures

## 1. Introduction to Data Structures

Data structures are ways of organising and storing data so that it can be accessed, modified, and processed efficiently.

Python provides four important built-in collection data types:

1. List
2. Tuple
3. Dictionary
4. Set

### Comparison of Python Data Structures

| Feature | List | Tuple | Dictionary | Set |
|---|---|---|---|---|
| Ordered | Yes | Yes | Yes (insertion order) | No guaranteed order |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Keys must be unique | Not allowed |
| Indexed | Yes | Yes | Accessed by keys | No |
| Syntax | `[]` | `()` | `{key: value}` | `{}` or `set()` |

---

# 2. Lists

A list is an ordered and mutable collection that can store multiple values.

Lists allow duplicate values and can contain different data types.

### 2.1 Creating Lists

```python
numbers = [10, 20, 30, 40, 50]

students = ["Alex", "John", "Sarah"]

mixed = [10, "Python", 3.14, True]

empty_list = []
```

### 2.2 Accessing List Elements

List indexing starts from zero.

```python
fruits = ["Apple", "Banana", "Orange", "Mango"]

print(fruits[0])
print(fruits[1])
print(fruits[3])
```

Output:

```text
Apple
Banana
Mango
```

### 2.3 Negative Indexing

Negative indexing accesses elements from the end of a list.

```python
fruits = ["Apple", "Banana", "Orange", "Mango"]

print(fruits[-1])
print(fruits[-2])
```

Output:

```text
Mango
Orange
```

### 2.4 List Slicing

Slicing extracts a portion of a list.

Syntax:

```python
list_name[start:stop:step]
```

- `start`: Starting index (included).
- `stop`: Ending index (excluded).
- `step`: Number of positions to move each time.

Example:

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
```

Output:

```text
[20, 30, 40]
[10, 20, 30]
[30, 40, 50, 60]
[10, 30, 50]
```

### 2.5 Modifying Lists

Lists are mutable, meaning their elements can be changed after creation.

```python
numbers = [10, 20, 30]

numbers[1] = 100

print(numbers)
```

Output:

```text
[10, 100, 30]
```

### 2.6 Adding Elements

**append()**

Adds an element to the end.

```python
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
```

Output:

```text
[10, 20, 30, 40]
```

**insert()**

Adds an element at a specified index.

```python
numbers = [10, 20, 30]

numbers.insert(1, 15)

print(numbers)
```

Output:

```text
[10, 15, 20, 30]
```

**extend()**

Adds multiple elements from another iterable.

```python
numbers = [10, 20]

numbers.extend([30, 40, 50])

print(numbers)
```

Output:

```text
[10, 20, 30, 40, 50]
```

### 2.7 Removing Elements

**remove()**

Removes the first matching value.

```python
numbers = [10, 20, 30, 20]

numbers.remove(20)

print(numbers)
```

Output:

```text
[10, 30, 20]
```

**pop()**

Removes and returns an element.

```python
numbers = [10, 20, 30]

removed = numbers.pop()

print(removed)
print(numbers)
```

Output:

```text
30
[10, 20]
```

**del**

Deletes an element or a section of a list.

```python
numbers = [10, 20, 30, 40]

del numbers[1]

print(numbers)
```

Output:

```text
[10, 30, 40]
```

**clear()**

Removes all elements.

```python
numbers = [10, 20, 30]

numbers.clear()

print(numbers)
```

Output:

```text
[]
```

### 2.8 Useful List Methods

| Method | Purpose |
|---|---|
| `append(x)` | Adds an element at the end |
| `insert(i, x)` | Inserts an element at an index |
| `extend(iterable)` | Adds multiple elements |
| `remove(x)` | Removes the first matching element |
| `pop(i)` | Removes and returns an element |
| `clear()` | Removes all elements |
| `index(x)` | Returns the first matching index |
| `count(x)` | Counts occurrences |
| `sort()` | Sorts the list in place |
| `reverse()` | Reverses the list in place |
| `copy()` | Creates a shallow copy |

Example:

```python
marks = [75, 90, 65, 80]

marks.sort()

print(marks)

marks.reverse()

print(marks)
```

Output:

```text
[65, 75, 80, 90]
[90, 80, 75, 65]
```

### 2.9 List Length

Use `len()` to find the number of elements.

```python
students = ["Alex", "John", "Sarah"]

print(len(students))
```

Output:

```text
3
```

### 2.10 Checking Membership

Use `in` and `not in` to check whether an element exists.

```python
fruits = ["Apple", "Banana", "Orange"]

print("Apple" in fruits)
print("Mango" not in fruits)
```

Output:

```text
True
True
```

---

# 3. Tuples

A tuple is an ordered and immutable collection.

Unlike lists, tuple elements cannot be modified after the tuple is created.

### 3.1 Creating Tuples

```python
numbers = (10, 20, 30, 40)

students = ("Alex", "John", "Sarah")

mixed = (10, "Python", 3.14, True)

empty_tuple = ()
```

### 3.2 Creating a Single-Element Tuple

A comma is required when creating a tuple with one element.

```python
single = (10,)

print(type(single))
```

Output:

```text
<class 'tuple'>
```

Without the comma, `(10)` is simply an integer expression.

### 3.3 Accessing Tuple Elements

Tuples support indexing and slicing.

```python
numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
```

Output:

```text
10
50
(20, 30, 40)
```

### 3.4 Tuple Immutability

Tuple elements cannot be reassigned.

```python
numbers = (10, 20, 30)

numbers[1] = 100
```

This produces a `TypeError`.

### 3.5 Tuple Methods

Tuples have two main built-in methods.

| Method | Purpose |
|---|---|
| `count(x)` | Counts occurrences |
| `index(x)` | Finds the first matching index |

Example:

```python
numbers = (10, 20, 30, 20, 40)

print(numbers.count(20))
print(numbers.index(30))
```

Output:

```text
2
2
```

### 3.6 Tuple Unpacking

Tuple unpacking assigns tuple elements to separate variables.

```python
student = ("Alex", 22, 3.8)

name, age, gpa = student

print(name)
print(age)
print(gpa)
```

Output:

```text
Alex
22
3.8
```

The number of variables must normally match the number of elements being unpacked.

### 3.7 When to Use Tuples

Tuples are useful when:

- Data should remain unchanged.
- Representing fixed records.
- Returning multiple values from a function.
- Storing coordinates or fixed configurations.

Example:

```python
coordinates = (7.8731, 80.7718)
```

---

# 4. Dictionaries

A dictionary stores data as key-value pairs.

Dictionaries are mutable and preserve insertion order.

Each key must be unique and hashable.

### 4.1 Creating Dictionaries

```python
student = {
    "name": "Alex",
    "age": 22,
    "gpa": 3.8
}
```

An empty dictionary:

```python
student = {}
```

### 4.2 Accessing Values

Values can be accessed using their keys.

```python
student = {
    "name": "Alex",
    "age": 22,
    "gpa": 3.8
}

print(student["name"])
print(student["age"])
```

Output:

```text
Alex
22
```

Accessing a missing key using square brackets produces a `KeyError`.

### 4.3 Using get()

The `get()` method retrieves a value without raising a `KeyError` when the key is missing.

```python
student = {
    "name": "Alex",
    "age": 22
}

print(student.get("name"))
print(student.get("gpa"))
print(student.get("gpa", "Not Available"))
```

Output:

```text
Alex
None
Not Available
```

### 4.4 Adding and Updating Values

```python
student = {
    "name": "Alex",
    "age": 22
}

student["gpa"] = 3.8

student["age"] = 23

print(student)
```

Output:

```text
{'name': 'Alex', 'age': 23, 'gpa': 3.8}
```

### 4.5 Removing Dictionary Elements

**pop()**

Removes a specified key and returns its value.

```python
student = {
    "name": "Alex",
    "age": 22
}

age = student.pop("age")

print(age)
print(student)
```

**popitem()**

Removes and returns the most recently inserted key-value pair.

```python
student = {
    "name": "Alex",
    "age": 22
}

print(student.popitem())
```

**del**

Deletes a specified key.

```python
del student["name"]
```

**clear()**

Removes all key-value pairs.

```python
student.clear()
```

### 4.6 Dictionary Methods

| Method | Purpose |
|---|---|
| `get(key)` | Retrieves a value safely |
| `keys()` | Returns dictionary keys |
| `values()` | Returns dictionary values |
| `items()` | Returns key-value pairs |
| `update()` | Updates dictionary contents |
| `pop(key)` | Removes a specified key |
| `popitem()` | Removes the last inserted pair |
| `clear()` | Removes all elements |
| `copy()` | Creates a shallow copy |

Example:

```python
student = {
    "name": "Alex",
    "age": 22,
    "gpa": 3.8
}

print(student.keys())
print(student.values())
print(student.items())
```

### 4.7 Iterating Through Dictionaries

**Iterating through keys:**

```python
student = {
    "name": "Alex",
    "age": 22,
    "gpa": 3.8
}

for key in student:
    print(key)
```

**Iterating through values:**

```python
for value in student.values():
    print(value)
```

**Iterating through keys and values:**

```python
for key, value in student.items():
    print(key, ":", value)
```

### 4.8 Nested Dictionaries

A dictionary can contain another dictionary.

```python
students = {
    "student1": {
        "name": "Alex",
        "age": 22
    },
    "student2": {
        "name": "John",
        "age": 23
    }
}

print(students["student1"]["name"])
```

Output:

```text
Alex
```

### 4.9 When to Use Dictionaries

Dictionaries are useful when:

- Data has meaningful labels.
- Information is stored as attributes.
- Fast key-based lookups are needed.
- Representing structured records.
- Working with JSON-like data.

Example:

```python
employee = {
    "employee_id": 101,
    "name": "Alex",
    "department": "Data Science",
    "salary": 75000
}
```

---

# 5. Sets

A set is an unordered collection of unique elements.

Sets automatically remove duplicate values.

### 5.1 Creating Sets

```python
numbers = {10, 20, 30, 40}

fruits = {"Apple", "Banana", "Orange"}

empty_set = set()
```

Important: `{}` creates an empty dictionary, not an empty set.

### 5.2 Duplicate Removal

```python
numbers = {10, 20, 20, 30, 30, 40}

print(numbers)
```

Output contains only unique elements:

```text
{10, 20, 30, 40}
```

The displayed order may vary.

### 5.3 Adding Elements

**add()**

Adds one element.

```python
numbers = {10, 20, 30}

numbers.add(40)

print(numbers)
```

**update()**

Adds elements from another iterable.

```python
numbers = {10, 20}

numbers.update([30, 40, 50])

print(numbers)
```

### 5.4 Removing Elements

**remove()**

Removes an element. Raises `KeyError` if it does not exist.

```python
numbers = {10, 20, 30}

numbers.remove(20)
```

**discard()**

Removes an element without raising an error if it is missing.

```python
numbers.discard(100)
```

**pop()**

Removes and returns an arbitrary element.

```python
numbers.pop()
```

**clear()**

Removes all elements.

```python
numbers.clear()
```

### 5.5 Set Operations

Set theory operations are useful for comparing collections of unique elements.

Consider:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

#### Union

Combines elements from both sets without duplicates.

```python
print(A | B)
print(A.union(B))
```

Result:

```text
{1, 2, 3, 4, 5, 6}
```

#### Intersection

Returns elements common to both sets.

```python
print(A & B)
print(A.intersection(B))
```

Result:

```text
{3, 4}
```

#### Difference

Returns elements in the first set that are not in the second.

```python
print(A - B)
print(A.difference(B))
```

Result:

```text
{1, 2}
```

#### Symmetric Difference

Returns elements that are in either set, but not both.

```python
print(A ^ B)
print(A.symmetric_difference(B))
```

Result:

```text
{1, 2, 5, 6}
```

### 5.6 Set Relationships

**issubset()**

Checks whether all elements of one set exist in another.

```python
A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))
```

Output:

```text
True
```

**issuperset()**

Checks whether a set contains all elements of another set.

```python
print(B.issuperset(A))
```

Output:

```text
True
```

**isdisjoint()**

Checks whether two sets have no common elements.

```python
A = {1, 2}
B = {3, 4}

print(A.isdisjoint(B))
```

Output:

```text
True
```

### 5.7 When to Use Sets

Sets are useful for:

- Removing duplicate values.
- Finding common elements.
- Comparing groups of data.
- Performing membership checks.
- Implementing mathematical set operations.

---

# 6. List Comprehensions

List comprehensions provide a concise way to create lists from existing iterables.

### 6.1 Basic Syntax

```python
new_list = [expression for item in iterable]
```

### Example

Traditional approach:

```python
numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)
```

Using list comprehension:

```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### 6.2 List Comprehension with Conditions

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)
```

Output:

```text
[2, 4, 6]
```

### 6.3 Conditional Expressions

A conditional expression can be included in the output expression.

```python
numbers = [1, 2, 3, 4, 5]

labels = ["Even" if n % 2 == 0 else "Odd" for n in numbers]

print(labels)
```

Output:

```text
['Odd', 'Even', 'Odd', 'Even', 'Odd']
```

### 6.4 Dictionary Comprehensions

Dictionaries can also be created using comprehensions.

```python
numbers = [1, 2, 3, 4]

squares = {n: n ** 2 for n in numbers}

print(squares)
```

Output:

```text
{1: 1, 2: 4, 3: 9, 4: 16}
```

### 6.5 Set Comprehensions

```python
numbers = [1, 2, 2, 3, 3, 4]

unique_squares = {n ** 2 for n in numbers}

print(unique_squares)
```

Output contains unique squared values:

```text
{1, 4, 9, 16}
```

---

# 7. Mutable vs Immutable Data Types

Mutability determines whether an object can be changed after it has been created.

### Mutable objects

Mutable objects can be modified after creation.

Examples:

- List
- Dictionary
- Set

```python
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
```

Output:

```text
[100, 20, 30]
```

### Immutable objects

Immutable objects cannot be modified after creation.

Examples:

- Integer
- Float
- String
- Boolean
- Tuple

```python
name = "Python"

name[0] = "J"
```

This produces a `TypeError`.

A new string can be created and assigned to the same variable:

```python
name = "Python"

name = "J" + name[1:]

print(name)
```

Output:

```text
Jython
```

### Important distinction

When a mutable object is changed, the existing object is modified.

When an immutable value is changed through reassignment, a new value is created and the variable is assigned to it.

---

# 8. Copying Collections

Understanding copying is important because assigning a collection to another variable does not necessarily create an independent copy.

### 8.1 Assignment and Shared References

```python
original = [10, 20, 30]

copied = original

copied[0] = 100

print(original)
print(copied)
```

Output:

```text
[100, 20, 30]
[100, 20, 30]
```

Both variables refer to the same list object.

### 8.2 Shallow Copy

A shallow copy creates a new outer collection, but nested mutable objects are still shared.

```python
original = [10, 20, 30]

copied = original.copy()

copied[0] = 100

print(original)
print(copied)
```

Output:

```text
[10, 20, 30]
[100, 20, 30]
```

### 8.3 Deep Copy

A deep copy recursively copies nested objects.

```python
import copy

original = [[10, 20], [30, 40]]

copied = copy.deepcopy(original)

copied[0][0] = 100

print(original)
print(copied)
```

Output:

```text
[[10, 20], [30, 40]]
[[100, 20], [30, 40]]
```

### Key Difference

| Type | Behaviour |
|---|---|
| Assignment | Creates another reference to the same object |
| Shallow copy | Creates a new outer object; nested objects may be shared |
| Deep copy | Recursively copies nested objects |

---

# 9. Choosing the Correct Data Structure

| Requirement | Recommended Structure |
|---|---|
| Store an ordered collection that can change | List |
| Store a fixed collection | Tuple |
| Store labelled key-value information | Dictionary |
| Store unique values | Set |
| Remove duplicates | Set |
| Access records using identifiers | Dictionary |
| Process data in sequence | List |
| Perform set operations | Set |

### Practical Example

Consider a university student management application.

```python
student = {
    "student_id": "IT2026001",
    "name": "Alex",
    "subjects": ["Python", "Database", "Statistics"],
    "grades": (85, 90, 78),
    "skills": {"Python", "SQL", "Python"}
}

print(student["name"])
print(student["subjects"])
print(student["grades"])
print(student["skills"])
```

This example combines all four collection types:

- Dictionary: Stores student information.
- List: Stores subjects.
- Tuple: Stores grades as a fixed collection.
- Set: Stores unique skills.

---

# 10. Connection to Data Science

Python data structures are fundamental to Data Science.

### Lists

Useful for storing sequences of values before processing them.

```python
temperatures = [28.5, 30.2, 29.8, 31.0]

average = sum(temperatures) / len(temperatures)

print(average)
```

### Dictionaries

Useful for representing structured records and configurations.

```python
sales = {
    "January": 50000,
    "February": 65000,
    "March": 72000
}

print(sales["February"])
```

### Sets

Useful for finding unique categories.

```python
departments = [
    "IT",
    "HR",
    "Finance",
    "IT",
    "HR"
]

unique_departments = set(departments)

print(unique_departments)
```

### Tuples

Useful for storing fixed values such as coordinates.

```python
location = (7.8731, 80.7718)
```

### Connection to Pandas

Pandas builds on Python's data-handling ecosystem and provides specialised structures:

- `Series`: One-dimensional labelled data.
- `DataFrame`: Two-dimensional tabular data.

These are more suitable for many real-world Data Science tasks than manually managing large collections using basic lists and dictionaries.

---

# 11. Common Beginner Mistakes

| Mistake | Explanation |
|---|---|
| Accessing an invalid list index | Produces `IndexError` |
| Modifying a tuple | Produces `TypeError` |
| Accessing a missing dictionary key | Can produce `KeyError` |
| Creating an empty set using `{}` | Creates an empty dictionary |
| Forgetting that `range()` excludes its stop value | The final value is not included |
| Using `remove()` on a missing set element | Produces `KeyError` |
| Confusing assignment with copying | Multiple variables may reference the same object |
| Expecting set order | Sets do not guarantee an iteration order |

---

# 12. Chapter Summary

In this chapter, we covered:

### Lists
- Creating and accessing lists.
- Positive and negative indexing.
- Slicing.
- Adding and removing elements.
- List methods.
- List comprehensions.

### Tuples
- Creating tuples.
- Indexing and slicing.
- Immutability.
- Tuple methods.
- Tuple unpacking.

### Dictionaries
- Key-value pairs.
- Accessing and modifying values.
- Dictionary methods.
- Iterating through dictionaries.
- Nested dictionaries.

### Sets
- Unique elements.
- Adding and removing elements.
- Union.
- Intersection.
- Difference.
- Symmetric difference.
- Set relationships.

### Additional Concepts
- Mutable and immutable objects.
- Assignment versus copying.
- Shallow and deep copying.
- Choosing the correct data structure.
- Applications in Data Science.

---

## 13. Key Takeaways

1. Lists are ordered and mutable.
2. Tuples are ordered and immutable.
3. Dictionaries store key-value pairs.
4. Dictionary keys must be unique and hashable.
5. Sets store unique elements without guaranteed order.
6. Indexing starts at zero.
7. Negative indexing accesses elements from the end.
8. Slicing extracts a portion of a sequence.
9. List comprehensions create lists concisely.
10. Mutable and immutable objects behave differently.
11. Assignment does not automatically create an independent copy.
12. The appropriate data structure depends on the problem.

---

**Chapter Status:** Reference Notes — Chapter 03

**Next Chapter:** Functions and Modules

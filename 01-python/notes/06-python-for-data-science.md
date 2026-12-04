# Python for Data Science

## 1. Introduction

Python is widely used in Data Science because it provides libraries for:

- Numerical computation
- Data manipulation
- Data cleaning
- Statistical analysis
- Data visualization
- Machine Learning

The major libraries covered in this chapter are:

| Library | Main purpose |
|---|---|
| NumPy | Numerical computing and arrays |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SciPy | Scientific and statistical computing |
| Scikit-learn | Machine Learning |

## 2. NumPy

NumPy (Numerical Python) is a library for numerical computing.

It provides efficient multidimensional arrays and mathematical operations.

### 2.1 Importing NumPy

```python
import numpy as np
```

The alias `np` is the standard convention.

### 2.2 Creating NumPy Arrays

```python
import numpy as np

numbers = np.array([10, 20, 30, 40])

print(numbers)
```

Creating a two-dimensional array:

```python
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(matrix)
```

### 2.3 Array Attributes

```python
print(matrix.ndim)   # Number of dimensions
print(matrix.shape)  # Dimensions of the array
print(matrix.size)   # Total number of elements
print(matrix.dtype)  # Data type of elements
```

### 2.4 Creating Special Arrays

```python
np.zeros((2, 3))       # Array filled with zeros
np.ones((2, 3))        # Array filled with ones
np.full((2, 3), 5)     # Array filled with a specific value
np.eye(3)              # Identity matrix
np.arange(0, 10, 2)    # Values with a specified step
np.linspace(0, 1, 5)   # Five equally spaced values
```

### 2.5 Array Indexing and Slicing

```python
numbers = np.array([10, 20, 30, 40, 50])

print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
```

Two-dimensional indexing:

```python
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(matrix[0, 1])
print(matrix[:, 1])
```

### 2.6 Mathematical Operations

```python
numbers = np.array([10, 20, 30])

print(numbers + 5)
print(numbers * 2)
print(numbers ** 2)
```

NumPy performs many operations element-wise.

### 2.7 Statistical Operations

```python
data = np.array([10, 20, 30, 40, 50])

print(np.mean(data))
print(np.median(data))
print(np.std(data))
print(np.var(data))
print(np.min(data))
print(np.max(data))
print(np.sum(data))
```

### 2.8 Reshaping Arrays

```python
numbers = np.arange(1, 7)

matrix = numbers.reshape(2, 3)

print(matrix)
```

The total number of elements must remain unchanged when reshaping.

### 2.9 Broadcasting

Broadcasting allows NumPy to perform operations between arrays with compatible shapes.

```python
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

result = matrix + np.array([10, 20, 30])

print(result)
```

The one-dimensional array is applied to each row.

### 2.10 Boolean Indexing

Boolean indexing selects elements based on conditions.

```python
numbers = np.array([10, 25, 30, 45, 50])

result = numbers[numbers > 30]

print(result)
```

Output:

```text
[45 50]
```

## 3. Pandas

Pandas is a library for data manipulation and analysis.

It provides two major data structures:

- Series
- DataFrame

### 3.1 Importing Pandas

```python
import pandas as pd
```

### 3.2 Series

A Series is a one-dimensional labelled data structure.

```python
marks = pd.Series([85, 90, 75, 88])

print(marks)
```

A Series can have custom indexes:

```python
marks = pd.Series(
    [85, 90, 75],
    index=["Amal", "Nimal", "Kamal"]
)
```

### 3.3 DataFrame

A DataFrame is a two-dimensional labelled tabular data structure.

```python
data = {
    "Name": ["Amal", "Nimal", "Kamal"],
    "Age": [22, 23, 21],
    "Marks": [85, 90, 75]
}

df = pd.DataFrame(data)

print(df)
```

### 3.4 Loading Data

CSV:

```python
df = pd.read_csv("students.csv")
```

Excel:

```python
df = pd.read_excel("students.xlsx")
```

JSON:

```python
df = pd.read_json("students.json")
```

### 3.5 Inspecting a Dataset

```python
df.head()       # First five rows
df.tail()       # Last five rows
df.shape        # Number of rows and columns
df.columns      # Column names
df.index        # Index information
df.dtypes       # Data types
df.info()       # Dataset structure
df.describe()   # Descriptive statistics
df.sample(5)    # Random sample of five rows
```

### 3.6 Selecting Columns

```python
df["Name"]
```

Selecting multiple columns:

```python
df[["Name", "Marks"]]
```

### 3.7 Selecting Rows with `loc` and `iloc`

`loc` selects using labels.

```python
df.loc[0]
df.loc[0, "Name"]
```

`iloc` selects using integer positions.

```python
df.iloc[0]
df.iloc[0, 1]
```

### 3.8 Filtering Data

```python
high_marks = df[df["Marks"] > 80]

print(high_marks)
```

Multiple conditions:

```python
result = df[
    (df["Marks"] > 80) &
    (df["Age"] < 23)
]
```

Use:

- `&` for AND
- `|` for OR
- `~` for NOT

Each condition should be enclosed in parentheses.

### 3.9 Adding and Updating Columns

```python
df["Passed"] = df["Marks"] >= 50

df["Marks"] = df["Marks"] + 5
```

### 3.10 Removing Columns and Rows

```python
df.drop(columns=["Age"], inplace=True)

df.drop(index=0, inplace=True)
```

`inplace=True` modifies the existing DataFrame.

Without it, `drop()` returns a modified DataFrame, leaving the original unchanged.

### 3.11 Sorting Data

```python
df.sort_values(by="Marks")
```

Descending order:

```python
df.sort_values(by="Marks", ascending=False)
```

### 3.12 Grouping Data

`groupby()` groups rows based on one or more columns.

```python
data = {
    "Department": ["IT", "IT", "HR", "HR"],
    "Salary": [100000, 120000, 80000, 90000]
}

df = pd.DataFrame(data)

result = df.groupby("Department")["Salary"].mean()

print(result)
```

Common aggregation functions:

- `sum()`
- `mean()`
- `median()`
- `min()`
- `max()`
- `count()`
- `std()`

### 3.13 Combining DataFrames

Concatenation:

```python
combined = pd.concat([df1, df2], ignore_index=True)
```

Merging:

```python
result = pd.merge(
    employees,
    departments,
    on="DepartmentID",
    how="inner"
)
```

Common merge types:

| Type | Meaning |
|---|---|
| Inner | Matching rows only |
| Left | All left rows and matching right rows |
| Right | All right rows and matching left rows |
| Outer | All rows from both DataFrames |

## 4. Data Cleaning with Pandas

Data cleaning is the process of identifying and handling incorrect, missing, duplicated, or inconsistent data.

### 4.1 Identifying Missing Values

```python
df.isnull()
df.isnull().sum()
df.notnull()
```

### 4.2 Removing Missing Values

```python
df.dropna()
```

Remove rows with missing values in a particular column:

```python
df.dropna(subset=["Age"])
```

### 4.3 Filling Missing Values

```python
df["Age"] = df["Age"].fillna(df["Age"].mean())
```

Other common strategies:

```python
df["Age"].fillna(df["Age"].median())
df["Name"].fillna("Unknown")
```

The appropriate strategy depends on the data distribution and meaning of the variable.

### 4.4 Identifying Duplicates

```python
df.duplicated()
df.duplicated().sum()
```

### 4.5 Removing Duplicates

```python
df.drop_duplicates(inplace=True)
```

### 4.6 Changing Data Types

```python
df["Age"] = df["Age"].astype(int)
```

For more flexible numeric conversion:

```python
df["Marks"] = pd.to_numeric(
    df["Marks"],
    errors="coerce"
)
```

`errors="coerce"` converts invalid values to missing values (`NaN`).

### 4.7 Renaming Columns

```python
df.rename(
    columns={
        "Name": "StudentName",
        "Marks": "ExamMarks"
    },
    inplace=True
)
```

### 4.8 Handling Outliers

Outliers are observations that are unusually far from the majority of the data.

The Interquartile Range (IQR) method is commonly used.

\[
IQR = Q_3 - Q_1
\]

Lower boundary:

\[
Q_1 - 1.5(IQR)
\]

Upper boundary:

\[
Q_3 + 1.5(IQR)
\]

Example:

```python
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["Salary"] < lower_bound) |
    (df["Salary"] > upper_bound)
]
```

Outliers should be investigated before removing them. They may represent errors or meaningful rare observations.

## 5. Data Visualization

Data visualization communicates patterns, relationships, distributions, and trends through graphical representations.

### 5.1 Matplotlib

Matplotlib is a general-purpose visualization library.

```python
import matplotlib.pyplot as plt
```

Line plot:

```python
x = [1, 2, 3, 4]
y = [10, 20, 15, 30]

plt.plot(x, y)

plt.title("Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()
```

Bar chart:

```python
categories = ["A", "B", "C"]
values = [20, 35, 25]

plt.bar(categories, values)

plt.title("Category Comparison")
plt.show()
```

Histogram:

```python
marks = [45, 55, 60, 70, 75, 80, 85, 90]

plt.hist(marks, bins=5)

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.show()
```

Scatter plot:

```python
height = [150, 160, 165, 170, 180]
weight = [50, 55, 60, 65, 80]

plt.scatter(height, weight)

plt.xlabel("Height")
plt.ylabel("Weight")

plt.show()
```

Box plot:

```python
plt.boxplot(marks)

plt.title("Marks Distribution")

plt.show()
```

### 5.2 Seaborn

Seaborn is a statistical visualization library built on Matplotlib.

```python
import seaborn as sns
import matplotlib.pyplot as plt
```

Count plot:

```python
sns.countplot(data=df, x="Department")

plt.show()
```

Histogram with density curve:

```python
sns.histplot(data=df, x="Salary", kde=True)

plt.show()
```

Box plot:

```python
sns.boxplot(data=df, x="Department", y="Salary")

plt.show()
```

Correlation heatmap:

```python
correlation = df.select_dtypes(
    include="number"
).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.show()
```

### 5.3 Choosing the Correct Chart

| Chart | Common use |
|---|---|
| Line plot | Trends over time |
| Bar chart | Comparing categories |
| Histogram | Distribution of numerical data |
| Scatter plot | Relationship between two numerical variables |
| Box plot | Distribution and potential outliers |
| Heatmap | Visualizing matrix values and correlations |
| Count plot | Frequency of categorical values |

## 6. Exploratory Data Analysis (EDA)

Exploratory Data Analysis is the process of examining and understanding a dataset before building models or making decisions.

Typical EDA workflow:

1. Load the dataset.
2. Inspect the dataset structure.
3. Examine data types.
4. Identify missing values.
5. Check duplicated records.
6. Calculate descriptive statistics.
7. Examine numerical distributions.
8. Explore categorical variables.
9. Investigate relationships between variables.
10. Identify possible outliers.
11. Summarize important findings.

Example:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("students.csv")

print(df.head())
print(df.info())
print(df.describe())

print(df.isnull().sum())
print(df.duplicated().sum())

sns.histplot(data=df, x="Marks", kde=True)

plt.show()

sns.boxplot(data=df, x="Marks")

plt.show()
```

EDA helps identify data-quality problems and generate useful questions for further analysis.

## 7. Basic Statistical Analysis with Python

### 7.1 Measures of Central Tendency

Mean:

```python
df["Marks"].mean()
```

Median:

```python
df["Marks"].median()
```

Mode:

```python
df["Marks"].mode()
```

### 7.2 Measures of Dispersion

Variance:

```python
df["Marks"].var()
```

Standard deviation:

```python
df["Marks"].std()
```

Range:

```python
df["Marks"].max() - df["Marks"].min()
```

### 7.3 Correlation

Correlation measures the strength and direction of association between two numerical variables.

```python
df["Height"].corr(df["Weight"])
```

Calculate a correlation matrix:

```python
df.corr(numeric_only=True)
```

Correlation does not necessarily imply causation.

### 7.4 Percentiles and Quantiles

```python
df["Marks"].quantile(0.25)
df["Marks"].quantile(0.50)
df["Marks"].quantile(0.75)
```

These correspond to the 25th, 50th, and 75th percentiles.

## 8. Saving Processed Data

Save a DataFrame as CSV:

```python
df.to_csv("cleaned_data.csv", index=False)
```

Save as Excel:

```python
df.to_excel("cleaned_data.xlsx", index=False)
```

Save as JSON:

```python
df.to_json("cleaned_data.json", orient="records", indent=4)
```

## 9. Recommended Data Science Workflow

A typical Python data-analysis workflow:

```text
Raw Dataset
     |
     v
Load Data with Pandas
     |
     v
Inspect Dataset
     |
     v
Data Cleaning
     |
     v
Exploratory Data Analysis
     |
     v
Statistical Analysis
     |
     v
Data Visualization
     |
     v
Prepare Features
     |
     v
Machine Learning
     |
     v
Evaluate Results
     |
     v
Save Findings and Outputs
```

## 10. Important Best Practices

- Use meaningful variable and column names.
- Inspect datasets before modifying them.
- Keep original raw data unchanged.
- Handle missing values based on context.
- Investigate outliers before removing them.
- Avoid unnecessary loops when vectorized operations are available.
- Use appropriate visualizations.
- Check data types before calculations.
- Use reproducible workflows.
- Document important cleaning decisions.
- Avoid data leakage when preparing machine-learning datasets.

## 11. Connection to the Data Science Career Path

| Skill | Practical application |
|---|---|
| NumPy | Numerical operations and array processing |
| Pandas | Data cleaning and transformation |
| Matplotlib | Custom visualizations |
| Seaborn | Statistical visualizations |
| EDA | Understanding real-world datasets |
| Statistical analysis | Discovering patterns and relationships |
| Data export | Preparing results for applications and reports |

These skills form an essential foundation for Data Analysis, Data Science, Machine Learning, and Data Engineering.

## 12. Key Takeaways

- NumPy provides efficient numerical arrays and operations.
- Pandas provides Series and DataFrames for data manipulation.
- Data cleaning improves data quality.
- Matplotlib and Seaborn support data visualization.
- EDA helps understand datasets before modelling.
- Statistical analysis helps summarize and investigate data.
- Reproducible workflows make analysis easier to maintain and verify.

**Learning objective:** Be able to load, inspect, clean, analyse, visualize, and export a real-world dataset using Python.

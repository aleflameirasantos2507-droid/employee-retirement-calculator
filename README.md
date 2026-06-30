# Employee Retirement Calculator

A beginner-friendly Python project that collects employee information, stores it in a dictionary, and estimates the employee's retirement age based on their hiring year and years of service.

## Features

- Stores employee information using a dictionary
- Records the employee's name
- Calculates the employee's current age
- Checks whether the employee has a work permit
- Records hiring year and salary
- Estimates the retirement age
- Displays all stored information

## Technologies Used

- Python 3
- `datetime`
- `time`

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/your-username/employee-retirement-calculator.git
```

2. Navigate to the project folder:

```bash
cd employee-retirement-calculator
```

3. Run the script:

```bash
python main.py
```

## Example

### Input

```text
Name: John
Birth year: 1995
Work permit (0 if none): 123456
Hiring year: 2020
Salary: 3500
```

### Output

```text
========================================
- Name: John
- Birth year: 1995
- Work permit: 123456
- Hiring year: 2020
- Salary: 3500
- Retirement age: 60
```

## Learning Objectives

This project demonstrates:

- Dictionaries (`dict`)
- User input handling
- Conditional statements
- Date and time manipulation with `datetime`
- Dictionary iteration using `items()`
- Basic retirement calculations

## Key Concepts

### Creating a Dictionary

```python
employee = {}
```

Creates an empty dictionary for storing employee information.

### Current Year

```python
datetime.datetime.now().year
```

Retrieves the current year from the system.

### Retirement Age Calculation

The program estimates the employee's retirement age based on:

- Current age
- Hiring year
- Required years of service (35 years)

### Dictionary Iteration

```python
for key, value in employee.items():
```

Prints every piece of stored information.

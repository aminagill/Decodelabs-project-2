# Expense Tracker

## Project Overview

Expense Tracker is a simple command-line application built with Python. It allows users to record daily expenses, view all saved expenses, calculate the total amount spent, delete expenses, and view basic expense statistics.

This project was created to practice Python fundamentals such as variables, lists, dictionaries, loops, conditional statements, and arithmetic operations while building a real-world application.


## Features

- Add a new expense
- View all recorded expenses
- Calculate the total amount spent
- Delete an expense by its name
- Display expense statistics
  - Total number of expenses
  - Highest expense
  - Lowest expense
  - Average expense
- Menu-driven interface
- Input validation for menu options


## Concepts Used

This project helped me practice:

- Variables
- User input (`input()`)
- Data types (`float`)
- Lists
- Dictionaries
- `append()` and `remove()`
- `if`, `elif`, and `else`
- `while` loops
- `for` loops
- `enumerate()`
- Arithmetic operations
- Accumulator pattern
- Built-in functions (`len()`, `max()`, `min()`)
- Basic command-line application development


## Project Structure

```text
expense_tracker.py
README.md
```

---

## How to Run

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in your terminal or command prompt.
4. Run the following command:

```bash
python expense_tracker.py
```


## Example Output

```text
1. Add Expense
2. View Expenses
3. View Total
4. Delete Expense
5. Statistics
6. Exit

Choose an Option: 1

Enter Expense Name: Food
Enter Amount: 500

Expense Added Successfully.

Example after adding multiple expenses:

```text
1. Food - Rs.500
2. Transport - Rs.300
3. Shopping - Rs.1200

Total Spent: Rs.2000
```

Statistics:

```text
------ Statistics ------

Total Expenses : 3
Total Spent : Rs.2000
Highest Expense : Shopping - Rs.1200
Lowest Expense : Transport - Rs.300
Average Expense : Rs.666.67
```

---

## Learning Outcomes

Working on this project gave me practical experience in:

- Building a menu-driven Python application
- Organizing data using lists and dictionaries
- Managing program flow with loops and conditional statements
- Performing calculations using the accumulator pattern
- Working with Python's built-in functions to analyze data
- Writing clean, readable, and structured code

## Future Improvements

Some features that can be added in future versions include:

- Save expenses in a JSON file
- Load saved expenses when the program starts
- Edit existing expenses
- Search expenses by name or category
- Add expense categories
- Display monthly or yearly reports

## Author

 Amina Fatima
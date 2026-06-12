# Python Expense Tracker

A command-line Expense Tracker built using Python and JSON file storage. This project helps users record and manage personal expenses directly from the terminal.

## Features

* Add new expenses
* Auto-generated expense IDs
* View expenses by category
* View all expenses
* Delete expenses
* Monthly expense reports
* Expense summary by category
* Expense statistics

  * Highest expense
  * Lowest expense
  * Average expense
  * Total expenses
* JSON-based data persistence

---

## Technologies Used

* Python
* JSON
* File Handling
* Dictionaries
* Lists
* Functions

---

## Project Structure

```text
expense-tracker/
│
├── expense_tracker.py
├── expense.json
└── README.md
```

---

## Expense Format

Expenses are stored in `expense.json` as:

```json
[
    {
        "id": 1,
        "amount": 500,
        "category": "Food",
        "date": "12-06-2026"
    }
]
```

---

## Menu Options

```text
1. Add Expense
2. Search Category
3. View All Expenses
4. Delete Expense
5. Month Wise Expense
6. Summary
7. Statistics
8. Exit
```

---

## Example Usage

### Add Expense

```text
Amount: 500
Category: Food
Date: 12-06-2026
```

### View Expenses

```text
500 | Food | 12-06-2026
300 | Travel | 15-06-2026
```

### Statistics

```text
Highest Expense : 2000
Lowest Expense  : 100
Average Expense : 650
Total Expense   : 5200
```

---

## Concepts Practiced

* JSON Serialization and Deserialization
* CRUD Operations
* File Handling
* Data Aggregation
* Searching and Filtering
* Menu-Driven Programs
* Python Functions
* Basic Data Analysis

---

## Future Improvements

* Expense Editing
* Category Validation
* Budget Tracking
* CSV Export
* Expense Charts using Matplotlib
* GUI Version with Tkinter

---

## Author

Vivek Kaloori

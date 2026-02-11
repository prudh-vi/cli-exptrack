# CLI Expense Tracker

CLI Expense Tracker is a beautiful command-line tool to manage daily expenses with a rich, interactive interface.  
It uses **Python**, **SQLite**, **SQLAlchemy ORM**, and **Rich** for an enhanced terminal experience.

---

## Features
- ➕ Add expenses  
- ✏️  Update expenses  
- ❌ Delete expenses  
- 🔍 Search expenses by date  
- 📊 Category-wise spending report  
- 💰 Set monthly budget  
- 📉 Get alert when budget is exceeded  
- 🎨 Beautiful, colorful terminal interface  
- 💾 Data stored permanently in a local SQLite file  

---

## Project Structure
```
cli-exptrack/
│
├── main.py                # Main CLI program with Rich UI
│
├── db/
│   ├── database.py        # Database engine + Base
│   └── models.py          # ORM models (Expense, Budget)
│
├── modules/
│   ├── expenses.py        # Add/Update/Delete expenses
│   ├── reports.py         # Category analytics
│   ├── budgets.py         # Budget handling
│   └── search.py          # Search operations
│
├── requirements.txt       # Project dependencies
└── README.md              # Documentation
```

---

## Installation

### 1. Clone or download the project
```bash
cd cli-exptrack
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python main.py
```

A SQLite database file (`fintrack.db`) will be created automatically on first run.

---

## How to Use

When the app runs, an interactive menu appears with the following options:

1. **Add Expense** – Record a new expense with title, amount, date, and category
2. **Update Expense** – Modify existing expense details by ID
3. **Delete Expense** – Remove an expense by ID
4. **Category Report** – View spending breakdown by category
5. **Set Budget** – Set a monthly spending limit
6. **Check Budget** – See if you've exceeded your monthly budget
7. **Search by Date** – Find all expenses from a specific date
0. **Exit** – Close the application

### Example Usage
```
Enter choice: 1
Title: Groceries
Amount: 45.50
Date (YYYY-MM-DD): 2025-02-11
Category: Food
✅ Expense added successfully!
```

---

## Technologies Used
- **Python 3.11+** – Programming language
- **SQLite** – Lightweight database
- **SQLAlchemy ORM** – Database modeling and queries
- **Rich** – Beautiful terminal formatting and colors

---

## Requirements
See `requirements.txt` for full list:
- SQLAlchemy
- Rich

---

## Purpose
This project is ideal for:
- Learning Python + databases integration
- Understanding SQLAlchemy ORM basics
- Building interactive CLI applications
- Writing clean, modular code
- Practicing personal finance management


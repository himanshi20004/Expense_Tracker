# Personal Expense Tracker

A simple full-stack Personal Expense Tracker built with **FastAPI**, **SQLModel**, **SQLite**, and a lightweight **HTML/JavaScript** frontend.

**Live Demo:** https://expense-tracker-api-le50.onrender.com/

![Personal Expense Tracker](screenshot.png)

## Features

- **Add Expenses**: Record expenses with a title, amount, category (`food`, `transport`, `bills`, `other`), date, and optional notes.
- **View & Filter**: List all expenses with optional filtering by `category` or `min_amount`.
- **Spending Summary**: Get a category-wise spending breakdown and grand total via `/expenses/summary`.
- **Update & Delete**: Partially update (`PATCH`) or delete (`DELETE`) existing expenses.

## Tech Stack

- **Backend**: FastAPI, SQLModel, SQLite
- **Frontend**: HTML, CSS, Vanilla JavaScript

## Getting Started

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

3. **Open in browser**:
   Navigate to `http://127.0.0.1:8000` to use the web UI, or `http://127.0.0.1:8000/docs` for interactive API documentation.

# Family Expense Tracker

A comprehensive financial management system for families to track assets, income, insurance, investments, and expenses.

## Features
- **Asset Tracking**: Monitor house, land, gold, vehicles, etc.
- **Income Management**: Track monthly salary, business, and other sources.
- **Insurance & Investments**: Keep records of policies, premiums, and market values.
- **Expense Module**: Detailed categorization (Food, Utility, Health, etc.).
- **Analytical Reports**: 12+ one-click financial reports generated via SQL.

## Technology Stack
- **Frontend**: HTML5, CSS3 (Modern Glassmorphism), Bootstrap 5
- **Backend**: Python Flask
- **Database**: MySQL

## Setup Instructions

### 1. Database Setup (XAMPP/MySQL)
- Open XAMPP Control Panel and start **Apache** and **MySQL**.
- Open [phpMyAdmin](http://localhost/phpmyadmin) or MySQL Workbench.
- Create a database named `family_expense_tracker`:
  ```sql
  CREATE DATABASE family_expense_tracker;
  ```
- The application will automatically create the tables on the first run using `sql/schema.sql`.

### 2. Python Environment
- Navigate to the project folder.
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

### 3. Run the App
- Start the Flask server:
  ```bash
  python app.py
  ```
- Open your browser and go to `http://127.0.0.1:5000`

## SQL Reports
The system provides the following reports via the "Reports" tab:
1. Total Family Assets
2. Total Monthly Income
3. Total Investment Value
4. Total Insurance Premium
5. Food Expense Summary
6. Utility Expense Summary
7. Education Expense Summary
8. Healthcare Expense Summary
9. Transportation Expense Summary
10. Entertainment Expense Summary
11. Total Expenses (Aggregated)
12. Monthly Savings (Income - Expenses)

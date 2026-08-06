-- Family Head Table
CREATE TABLE IF NOT EXISTS family_head(
    family_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20)
);

-- Assets Table
CREATE TABLE IF NOT EXISTS assets(
    asset_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    asset_name VARCHAR(100),
    asset_type VARCHAR(50),
    asset_value DECIMAL(15,2),
    purchase_date DATE,
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Income Sources Table
CREATE TABLE IF NOT EXISTS income_sources(
    income_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    source_name VARCHAR(100),
    source_type VARCHAR(50),
    monthly_income DECIMAL(12,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Insurance Table
CREATE TABLE IF NOT EXISTS insurance(
    policy_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    insurance_type VARCHAR(50),
    company_name VARCHAR(100),
    premium_amount DECIMAL(10,2),
    maturity_date DATE,
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Investments Table
CREATE TABLE IF NOT EXISTS investments(
    investment_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    investment_name VARCHAR(100),
    investment_type VARCHAR(50),
    amount_invested DECIMAL(12,2),
    current_value DECIMAL(12,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Food Expenses
CREATE TABLE IF NOT EXISTS food_expenses(
    expense_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    amount DECIMAL(10,2),
    description VARCHAR(200),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Utility Expenses
CREATE TABLE IF NOT EXISTS utility_expenses(
    utility_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    utility_type VARCHAR(50),
    amount DECIMAL(10,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Education Expenses
CREATE TABLE IF NOT EXISTS education_expenses(
    education_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    institution VARCHAR(100),
    amount DECIMAL(10,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Healthcare Expenses
CREATE TABLE IF NOT EXISTS healthcare_expenses(
    healthcare_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    hospital_name VARCHAR(100),
    amount DECIMAL(10,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Transportation Expenses
CREATE TABLE IF NOT EXISTS transportation_expenses(
    transport_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    transport_type VARCHAR(50),
    amount DECIMAL(10,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Entertainment Expenses
CREATE TABLE IF NOT EXISTS entertainment_expenses(
    entertainment_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    expense_date DATE,
    activity VARCHAR(100),
    amount DECIMAL(10,2),
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

-- Loan Payments
CREATE TABLE IF NOT EXISTS loan_payments(
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    family_id INT,
    loan_name VARCHAR(100),
    amount DECIMAL(10,2),
    payment_date DATE,
    FOREIGN KEY(family_id) REFERENCES family_head(family_id)
);

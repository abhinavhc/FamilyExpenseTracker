from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import db
import os

app = Flask(__name__)
app.secret_key = "family_expense_tracker_secret"

def init_db():
    schema_path = os.path.join(os.path.dirname(__file__), 'sql', 'schema.sql')
    if os.path.exists(schema_path):
        with open(schema_path, 'r') as f:
            schema = f.read()
            # Split schema into individual commands
            commands = schema.split(';')
            conn = db.get_connection()
            if conn:
                cursor = conn.cursor()
                for cmd in commands:
                    if cmd.strip():
                        cursor.execute(cmd)
                conn.commit()
                cursor.close()
                conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/assets', methods=['GET', 'POST'])
def assets():
    if request.method == 'POST':
        name = request.form.get('asset_name')
        asset_type = request.form.get('asset_type')
        value = request.form.get('asset_value')
        date = request.form.get('purchase_date')
        # Hardcoding family_id=1 for simplicity as per requirement focus
        db.execute_query("INSERT INTO assets (family_id, asset_name, asset_type, asset_value, purchase_date) VALUES (1, %s, %s, %s, %s)", (name, asset_type, value, date))
        flash("Asset added successfully!")
        return redirect(url_for('assets'))
    
    assets_list = db.execute_query("SELECT * FROM assets")
    return render_template('assets.html', assets=assets_list)

@app.route('/income', methods=['GET', 'POST'])
def income():
    if request.method == 'POST':
        name = request.form.get('source_name')
        source_type = request.form.get('source_type')
        income_val = request.form.get('monthly_income')
        db.execute_query("INSERT INTO income_sources (family_id, source_name, source_type, monthly_income) VALUES (1, %s, %s, %s)", (name, source_type, income_val))
        flash("Income source added!")
        return redirect(url_for('income'))
    
    income_list = db.execute_query("SELECT * FROM income_sources")
    return render_template('income.html', income=income_list)

@app.route('/insurance', methods=['GET', 'POST'])
def insurance():
    if request.method == 'POST':
        ins_type = request.form.get('insurance_type')
        company = request.form.get('company_name')
        premium = request.form.get('premium_amount')
        maturity = request.form.get('maturity_date')
        db.execute_query("INSERT INTO insurance (family_id, insurance_type, company_name, premium_amount, maturity_date) VALUES (1, %s, %s, %s, %s)", (ins_type, company, premium, maturity))
        flash("Insurance policy added!")
        return redirect(url_for('insurance'))
    
    insurance_list = db.execute_query("SELECT * FROM insurance")
    return render_template('insurance.html', insurance=insurance_list)

@app.route('/investments', methods=['GET', 'POST']) # Mistyped investments in request, fixing here
def investments():
    if request.method == 'POST':
        name = request.form.get('investment_name')
        inv_type = request.form.get('investment_type')
        invested = request.form.get('amount_invested')
        current = request.form.get('current_value')
        db.execute_query("INSERT INTO investments (family_id, investment_name, investment_type, amount_invested, current_value) VALUES (1, %s, %s, %s, %s)", (name, inv_type, invested, current))
        flash("Investment record added!")
        return redirect(url_for('investments'))
    
    investments_list = db.execute_query("SELECT * FROM investments")
    return render_template('investments.html', investments=investments_list)

@app.route('/expenses', methods=['GET', 'POST'])
def expenses():
    if request.method == 'POST':
        category = request.form.get('category')
        amount = request.form.get('amount')
        date = request.form.get('expense_date')
        desc = request.form.get('description')
        
        table_map = {
            'food': 'food_expenses',
            'utility': 'utility_expenses',
            'education': 'education_expenses',
            'healthcare': 'healthcare_expenses',
            'transportation': 'transportation_expenses',
            'entertainment': 'entertainment_expenses',
            'loan': 'loan_payments'
        }
        
        table = table_map.get(category)
        if table:
            if category == 'utility':
                u_type = request.form.get('utility_type')
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, utility_type, amount) VALUES (1, %s, %s, %s)", (date, u_type, amount))
            elif category == 'education':
                inst = request.form.get('institution')
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, institution, amount) VALUES (1, %s, %s, %s)", (date, inst, amount))
            elif category == 'healthcare':
                hosp = request.form.get('hospital_name')
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, hospital_name, amount) VALUES (1, %s, %s, %s)", (date, hosp, amount))
            elif category == 'transportation':
                t_type = request.form.get('transport_type')
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, transport_type, amount) VALUES (1, %s, %s, %s)", (date, t_type, amount))
            elif category == 'entertainment':
                activity = request.form.get('activity')
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, activity, amount) VALUES (1, %s, %s, %s)", (date, activity, amount))
            elif category == 'loan':
                l_name = request.form.get('loan_name')
                db.execute_query(f"INSERT INTO {table} (family_id, loan_name, amount, payment_date) VALUES (1, %s, %s, %s)", (l_name, amount, date))
            else: # food
                db.execute_query(f"INSERT INTO {table} (family_id, expense_date, amount, description) VALUES (1, %s, %s, %s)", (date, amount, desc))
            
            flash(f"{category.capitalize()} expense added!")
        
        return redirect(url_for('expenses'))
    
    return render_template('expenses.html')

@app.route('/reports')
def reports():
    # Reports queries defined in requirements
    r1 = db.execute_query("SELECT SUM(asset_value) as total FROM assets")[0]['total'] or 0
    r2 = db.execute_query("SELECT SUM(monthly_income) as total FROM income_sources")[0]['total'] or 0
    r3 = db.execute_query("SELECT SUM(current_value) as total FROM investments")[0]['total'] or 0
    r4 = db.execute_query("SELECT SUM(premium_amount) as total FROM insurance")[0]['total'] or 0
    r5 = db.execute_query("SELECT SUM(amount) as total FROM food_expenses")[0]['total'] or 0
    r6 = db.execute_query("SELECT SUM(amount) as total FROM utility_expenses")[0]['total'] or 0
    r7 = db.execute_query("SELECT SUM(amount) as total FROM education_expenses")[0]['total'] or 0
    r8 = db.execute_query("SELECT SUM(amount) as total FROM healthcare_expenses")[0]['total'] or 0
    r9 = db.execute_query("SELECT SUM(amount) as total FROM transportation_expenses")[0]['total'] or 0
    r10 = db.execute_query("SELECT SUM(amount) as total FROM entertainment_expenses")[0]['total'] or 0
    
    total_exp_query = """
    SELECT (
        IFNULL((SELECT SUM(amount) FROM food_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM utility_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM education_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM healthcare_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM transportation_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM entertainment_expenses),0)+
        IFNULL((SELECT SUM(amount) FROM loan_payments),0)
    ) AS total_expenses;
    """
    r11 = db.execute_query(total_exp_query)[0]['total_expenses'] or 0
    
    savings_query = """
    SELECT (
        IFNULL((SELECT SUM(monthly_income) FROM income_sources), 0) -
        (
            IFNULL((SELECT SUM(amount) FROM food_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM utility_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM education_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM healthcare_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM transportation_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM entertainment_expenses),0)+
            IFNULL((SELECT SUM(amount) FROM loan_payments),0)
        )
    ) AS savings;
    """
    r12 = db.execute_query(savings_query)[0]['savings'] or 0

    # Advanced Reports
    highest_query = """
    SELECT category, total FROM (
        SELECT 'Food' as category, IFNULL(SUM(amount), 0) as total FROM food_expenses
        UNION ALL SELECT 'Utility', IFNULL(SUM(amount), 0) FROM utility_expenses
        UNION ALL SELECT 'Education', IFNULL(SUM(amount), 0) FROM education_expenses
        UNION ALL SELECT 'Healthcare', IFNULL(SUM(amount), 0) FROM healthcare_expenses
        UNION ALL SELECT 'Transportation', IFNULL(SUM(amount), 0) FROM transportation_expenses
        UNION ALL SELECT 'Entertainment', IFNULL(SUM(amount), 0) FROM entertainment_expenses
        UNION ALL SELECT 'Loans', IFNULL(SUM(amount), 0) FROM loan_payments
    ) AS combined 
    WHERE total > 0
    ORDER BY total DESC LIMIT 1;
    """
    highest_res = db.execute_query(highest_query)
    highest_category = highest_res[0] if highest_res else {"category": "N/A", "total": 0}

    return render_template('reports.html', 
        r1=r1, r2=r2, r3=r3, r4=r4, r5=r5, r6=r6, r7=r7, r8=r8, r9=r9, r10=r10, r11=r11, r12=r12,
        highest_category=highest_category
    )

@app.route('/insights')
def insights():
    return render_template('insights.html')

@app.route('/insight/networth')
def api_net_worth():
    query = """
    SELECT (
        IFNULL((SELECT SUM(asset_value) FROM assets), 0) + 
        IFNULL((SELECT SUM(current_value) FROM investments), 0) - 
        IFNULL((SELECT SUM(amount) FROM loan_payments), 0)
    ) AS net_worth;
    """
    res = db.execute_query(query)
    val = res[0]['net_worth'] if res else 0
    return jsonify({"net_worth": float(val)})

@app.route('/insight/monthly_expense')
def api_monthly_expense():
    query = """
    SELECT 
        DATE_FORMAT(expense_date, '%Y-%m') as month,
        SUM(amount) as total_amount
    FROM (
        SELECT expense_date, amount FROM food_expenses
        UNION ALL SELECT expense_date, amount FROM utility_expenses
        UNION ALL SELECT expense_date, amount FROM education_expenses
        UNION ALL SELECT expense_date, amount FROM healthcare_expenses
        UNION ALL SELECT expense_date, amount FROM transportation_expenses
        UNION ALL SELECT expense_date, amount FROM entertainment_expenses
        UNION ALL SELECT payment_date as expense_date, amount FROM loan_payments
    ) AS all_expenses
    WHERE expense_date IS NOT NULL
    GROUP BY month
    ORDER BY month DESC;
    """
    res = db.execute_query(query)
    results = [{"month": row['month'], "total_amount": float(row['total_amount'])} for row in res] if res else []
    return jsonify(results)

@app.route('/insight/highest_expense')
def api_highest_expense():
    query = """
    SELECT category, total FROM (
        SELECT 'Food' as category, IFNULL(SUM(amount), 0) as total FROM food_expenses
        UNION ALL SELECT 'Utility', IFNULL(SUM(amount), 0) FROM utility_expenses
        UNION ALL SELECT 'Education', IFNULL(SUM(amount), 0) FROM education_expenses
        UNION ALL SELECT 'Healthcare', IFNULL(SUM(amount), 0) FROM healthcare_expenses
        UNION ALL SELECT 'Transportation', IFNULL(SUM(amount), 0) FROM transportation_expenses
        UNION ALL SELECT 'Entertainment', IFNULL(SUM(amount), 0) FROM entertainment_expenses
        UNION ALL SELECT 'Loans', IFNULL(SUM(amount), 0) FROM loan_payments
    ) AS combined 
    ORDER BY total DESC LIMIT 1;
    """
    res = db.execute_query(query)
    result = {"category": res[0]['category'], "total": float(res[0]['total'])} if res else {"category": "N/A", "total": 0.0}
    return jsonify(result)

@app.route('/insight/income_vs_expense')
def api_income_vs_expense():
    query = """
    SELECT 
        (SELECT IFNULL(SUM(monthly_income), 0) FROM income_sources) as total_monthly_income,
        (
            IFNULL((SELECT SUM(amount) FROM food_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM utility_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM education_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM healthcare_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM transportation_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM entertainment_expenses), 0) +
            IFNULL((SELECT SUM(amount) FROM loan_payments), 0)
        ) as total_expenses;
    """
    res = db.execute_query(query)
    if res:
        income = float(res[0]['total_monthly_income'])
        expenses = float(res[0]['total_expenses'])
        savings = income - expenses
        return jsonify({
            "total_monthly_income": income,
            "total_expenses": expenses,
            "savings": savings
        })
    return jsonify({
        "total_monthly_income": 0.0,
        "total_expenses": 0.0,
        "savings": 0.0
    })

@app.route('/insight/asset_distribution')
def api_asset_distribution():
    query = """
    SELECT asset_type, SUM(asset_value) as total_value, COUNT(*) as count 
    FROM assets 
    GROUP BY asset_type 
    ORDER BY total_value DESC;
    """
    res = db.execute_query(query)
    results = [{"asset_type": row['asset_type'], "total_value": float(row['total_value']), "count": row['count']} for row in res] if res else []
    return jsonify(results)

@app.route('/insight/insurance_overview')
def api_insurance_overview():
    query = """
    SELECT insurance_type, SUM(premium_amount) as total_premiums, COUNT(*) as count 
    FROM insurance 
    GROUP BY insurance_type 
    ORDER BY total_premiums DESC;
    """
    res = db.execute_query(query)
    results = [{"insurance_type": row['insurance_type'], "total_premiums": float(row['total_premiums']), "count": row['count']} for row in res] if res else []
    return jsonify(results)

if __name__ == '__main__':
    # Create family head if not exists
    init_db()
    # Check if family head exists, if not insert one (required for FK constraints)
    head = db.execute_query("SELECT * FROM family_head WHERE family_id = 1")
    if not head:
        db.execute_query("INSERT INTO family_head (family_id, full_name, email, phone) VALUES (1, 'Admin', 'admin@family.com', '1234567890')")
    
    app.run(debug=True)

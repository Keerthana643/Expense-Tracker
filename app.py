from flask import Flask, request, redirect

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "")

        if description and amount:
            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "description": description,
                        "amount": amount,
                        "category": category
                    })

            except ValueError:
                pass

        return redirect("/")

    total = sum(expense["amount"] for expense in expenses)

    items = "".join(
        f"<tr>"
        f"<td>{expense['description']}</td>"
        f"<td>{expense['category']}</td>"
        f"<td>₹{expense['amount']:.2f}</td>"
        f"</tr>"
        for expense in expenses
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Expense Tracker</title>

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                margin: 0;
                padding: 40px;
                min-height: 100vh;
            }}

            .container {{
                max-width: 1000px;
                margin: auto;
                background: white;
                padding: 30px;
                border-radius: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }}

            h1 {{
                text-align: center;
                color: #4a3b8f;
                font-size: 36px;
            }}

            h2 {{
                color: #333;
                margin-top: 30px;
            }}

            form {{
                display: flex;
                gap: 12px;
                flex-wrap: wrap;
                background: #f0edff;
                padding: 20px;
                border-radius: 12px;
            }}

            input, select {{
                padding: 12px;
                border: 1px solid #ccc;
                border-radius: 8px;
                font-size: 15px;
                flex: 1;
            }}

            button {{
                background: #667eea;
                color: white;
                padding: 12px 20px;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                cursor: pointer;
            }}

            button:hover {{
                background: #764ba2;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 15px;
            }}

            th {{
                background: #667eea;
                color: white;
                padding: 15px;
                text-align: center;
            }}

            td {{
                padding: 15px;
                text-align: center;
                border-bottom: 1px solid #ddd;
            }}

            tr:nth-child(even) {{
                background: #f3f0ff;
            }}

            .total {{
                background: #e8f5e9;
                color: #2e7d32;
                padding: 20px;
                border-radius: 12px;
                text-align: center;
                margin-top: 25px;
            }}
        </style>

    </head>

    <body>

    <div class="container">

        <h1>Expense Tracker</h1>

        <h2>Add New Expense</h2>

        <form method="post">

            <input name="description"
                   placeholder="Expense Description"
                   required>

            <input name="amount"
                   type="number"
                   step="0.01"
                   min="0.01"
                   placeholder="Amount (₹)"
                   required>

            <select name="category" required>
                <option value="">Select Category</option>
                <option value="Food">Food</option>
                <option value="Travel">Travel</option>
                <option value="Education">Education</option>
                <option value="Shopping">Shopping</option>
                <option value="Entertainment">Entertainment</option>
                <option value="Others">Others</option>
            </select>

            <button type="submit">Add Expense</button>

        </form>

        <h2>My Expenses</h2>

        <table>
            <tr>
                <th>Description</th>
                <th>Category</th>
                <th>Amount</th>
            </tr>

            {items}

        </table>

        <div class="total">
            <h2>Total Expenses: ₹{total:.2f}</h2>
        </div>

    </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
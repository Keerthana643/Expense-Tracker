from flask import Flask, render_template, request, redirect
from markupsafe import escape
import math

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "")

        if description and amount and category:
            try:
                amount = float(amount)

                if amount > 0 and math.isfinite(amount):
                    expenses.append({
                        "description": escape(description),
                        "amount": amount,
                        "category": escape(category)
                    })

            except ValueError:
                pass

        return redirect("/")

    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
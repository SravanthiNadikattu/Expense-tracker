from flask import Blueprint, render_template, request, redirect, session
from app.utils.charts import generate_category_charts, generate_trend_chart

main = Blueprint("main", __name__)

# ---------------- ENTRY PAGE ----------------
@main.route("/")
def home():
    return render_template("entry.html")

# ---------------- ANALYZE BUTTON ----------------
@main.route("/analyze", methods=["POST"])
def analyze():
    # Read form values
    salary = float(request.form["salary"])
    food = float(request.form["food"])
    rent = float(request.form["rent"])
    shopping = float(request.form["shopping"])
    petrol = float(request.form["petrol"])
    others = float(request.form["others"])

    # Store in session (temporary, clean approach)
    session["data"] = {
        "income": salary,
        "food": food,
        "rent": rent,
        "shopping": shopping,
        "petrol": petrol,
        "others": others
    }

    return redirect("/dashboard")

# ---------------- DASHBOARD ----------------
@main.route("/dashboard")
def dashboard():
    data = session.get("data")

    if not data:
        return redirect("/")

    income = data["income"]
    rent = data["rent"]

    variable = {
        "Food": data["food"],
        "Shopping": data["shopping"],
        "Petrol": data["petrol"],
        "Others": data["others"]
    }

    total_variable = sum(variable.values())
    total_expense = rent + total_variable
    balance = income - total_expense

    highest = max(variable, key=variable.get) if variable else None
    lowest = min(variable, key=variable.get) if variable else None

    # Generate charts using variable data
    generate_category_charts(variable)
    generate_trend_chart(variable)

    return render_template(
        "dashboard.html",
        income=income,
        rent=rent,
        total_expense=total_expense,
        balance=balance,
        variable_totals=variable,
        highest=highest,
        lowest=lowest
    )

from flask import send_file
from app.utils.pdf_report import generate_pdf

@main.route("/download-report")
def download_report():
    data = session.get("data")

    if not data:
        return redirect("/")

    income = data["income"]
    rent = data["rent"]

    variable = {
        "Food": data["food"],
        "Shopping": data["shopping"],
        "Petrol": data["petrol"],
        "Others": data["others"]
    }

    total_variable = sum(variable.values())
    total_expense = rent + total_variable
    balance = income - total_expense

    pdf_path = generate_pdf({
        "income": income,
        "expense": total_expense,
        "balance": balance,
        "categories": variable,
        "rent": rent
    })

    return send_file(pdf_path, as_attachment=True)
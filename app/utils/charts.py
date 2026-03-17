import matplotlib.pyplot as plt
import os

CHART_PATH = "static/charts"

def ensure_dir():
    if not os.path.exists(CHART_PATH):
        os.makedirs(CHART_PATH)

# ---------------- PIE & BAR (VARIABLE EXPENSES) ----------------
def generate_category_charts(variable_expenses: dict):
    ensure_dir()

    categories = list(variable_expenses.keys())
    amounts = list(variable_expenses.values())

    if not categories:
        return

    # PIE CHART
    plt.figure()
    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=140
    )
    plt.title("Variable Expense Distribution")
    plt.savefig(f"{CHART_PATH}/pie.png")
    plt.close()

    # BAR CHART
    plt.figure()
    plt.bar(categories, amounts)
    plt.title("Category-wise Variable Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(f"{CHART_PATH}/bar.png")
    plt.close()

# ---------------- TREND CHART ----------------
def generate_trend_chart(variable_expenses: dict):
    """
    Trend here represents relative spending comparison
    (since this is a one-shot analysis, not time-series)
    """
    ensure_dir()

    categories = list(variable_expenses.keys())
    amounts = list(variable_expenses.values())

    if not categories:
        return

    plt.figure()
    plt.plot(categories, amounts, marker="o")
    plt.title("Spending Trend Across Categories")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"{CHART_PATH}/line.png")
    plt.close()
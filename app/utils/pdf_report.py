import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Absolute path to reports folder
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
REPORT_DIR = os.path.join(BASE_DIR, "reports")

def generate_pdf(data: dict):
    """
    Generates expense analysis PDF and returns file path
    """

    # 🔴 ENSURE reports/ DIRECTORY EXISTS
    os.makedirs(REPORT_DIR, exist_ok=True)

    pdf_path = os.path.join(REPORT_DIR, "expense_report.pdf")

    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4

    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Personal Expense Analysis Report")

    y -= 40
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Total Income: ₹ {data['income']}")

    y -= 20
    c.drawString(50, y, f"Total Expense: ₹ {data['expense']}")

    y -= 20
    c.drawString(50, y, f"Remaining Balance: ₹ {data['balance']}")

    y -= 30
    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "Fixed Expense")

    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Rent: ₹ {data['rent']}")

    y -= 30
    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, y, "Variable Expenses")

    c.setFont("Helvetica", 12)
    for category, amount in data["categories"].items():
        y -= 20
        c.drawString(70, y, f"{category}: ₹ {amount}")

    c.showPage()
    c.save()

    return pdf_path
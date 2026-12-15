from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
from io import BytesIO


def generate_management_report(kpis, ai_summary, insights, recommendations):
    """
    Generate a downloadable Word management report
    using Python-calculated financial results.
    """

    document = Document()

    # ==========================================
    # Report Formatting
    # ==========================================

    section = document.sections[0]

    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

    normal_style = document.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(11)

    # ==========================================
    # Title
    # ==========================================

    title = document.add_heading("Banking Financial Risk Analytics", level=0)

    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = document.add_paragraph("AI-Powered Financial Management Report")

    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.add_paragraph(
        f"Report Generated: " f"{datetime.now().strftime('%d %B %Y, %I:%M %p')}"
    )

    document.add_paragraph("Data Source: Uploaded Banking Excel Workbook")

    document.add_paragraph("Prepared Using: Python, Pandas, Streamlit and Ollama")

    # ==========================================
    # 1. Executive Summary
    # ==========================================

    document.add_heading("1. Executive Financial Summary", level=1)

    document.add_paragraph(ai_summary or "Executive summary not generated.")

    # ==========================================
    # 2. Financial KPI Table
    # ==========================================

    document.add_heading("2. Financial KPI Analysis", level=1)

    table = document.add_table(rows=1, cols=2)

    table.style = "Light Shading Accent 1"

    table.rows[0].cells[0].text = "Financial KPI"
    table.rows[0].cells[1].text = "Value"

    currency_metrics = {
        "Total Loan Amount",
        "Average Loan Amount",
        "Total Amount Due",
        "Total Repayments Received",
        "Total Outstanding Amount",
    }

    for key, value in kpis.items():

        row = table.add_row().cells

        row[0].text = key

        if key in currency_metrics:
            row[1].text = f"INR {value:,.2f}"

        elif key == "Overdue Percentage":
            row[1].text = f"{value:.2f}%"

        elif isinstance(value, int):
            row[1].text = f"{value:,}"

        else:
            row[1].text = str(value)

    # ==========================================
    # 3. Business Insights
    # ==========================================

    document.add_heading("3. Python-Calculated Business Insights", level=1)

    for index, (name, result) in enumerate(insights.items(), start=1):

        document.add_heading(f"3.{index} {name}", level=2)

        entity = result.get("Name", "Unavailable")
        value = result.get("Value")

        document.add_paragraph(f"Entity: {entity}")

        if value is None:
            document.add_paragraph("Calculated Value: Unavailable")

        elif name == "Highest Risk Loan Type":
            document.add_paragraph(
                f"High/Critical Risk Repayment Records: " f"{int(value):,}"
            )

        else:
            document.add_paragraph(f"Calculated Amount: INR {value:,.2f}")

    # ==========================================
    # 4. AI Recommendations
    # ==========================================

    document.add_heading("4. AI Management Recommendations", level=1)

    document.add_paragraph(
        recommendations or "Management recommendations not generated."
    )

    # ==========================================
    # 5. Risk Observations
    # ==========================================

    document.add_heading("5. Financial Risk Observations", level=1)

    document.add_paragraph(
        "Financial risk categories are based on " "repayment overdue days."
    )

    risk_table = document.add_table(rows=1, cols=2)

    risk_table.style = "Light Shading Accent 1"

    risk_table.rows[0].cells[0].text = "Overdue Days"
    risk_table.rows[0].cells[1].text = "Risk Category"

    risk_rules = [
        ("0", "Low Risk"),
        ("1-30", "Medium Risk"),
        ("31-60", "High Risk"),
        ("More than 60", "Critical Risk"),
    ]

    for days, category in risk_rules:

        row = risk_table.add_row().cells

        row[0].text = days
        row[1].text = category

    document.add_paragraph(
        "Risk classifications are analytical indicators "
        "and do not independently confirm loan default."
    )

    # ==========================================
    # 6. Conclusion
    # ==========================================

    document.add_heading("6. Conclusion", level=1)

    document.add_paragraph(
        "This report summarizes the banking loan "
        "portfolio, repayment collections, outstanding "
        "installment balances, and financial risk "
        "indicators using a synthetic dataset."
    )

    document.add_paragraph(
        "Financial calculations were performed using "
        "Python and Pandas. Generative AI was used "
        "to explain the calculated results and provide "
        "management recommendations."
    )

    document.add_paragraph(
        "The findings support financial monitoring "
        "and decision-making exercises. They should "
        "not be interpreted as actual banking results."
    )

    # ==========================================
    # Save Report in Memory
    # ==========================================

    report_buffer = BytesIO()

    document.save(report_buffer)

    report_buffer.seek(0)

    return report_buffer.getvalue()

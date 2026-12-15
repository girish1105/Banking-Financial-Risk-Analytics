import pandas as pd

REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID",
    ],
    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Tenure_Months",
        "EMI_Amount",
        "Application_Date",
        "Loan_Status",
        "Branch_ID",
    ],
    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status",
    ],
    "Branch_Details": ["Branch_ID", "Branch_Name", "City", "Region"],
}


def validate_workbook(uploaded_file):
    """Validate the required Excel sheets and columns."""

    errors = []
    datasets = {}

    try:
        excel_file = pd.ExcelFile(uploaded_file, engine="openpyxl")

        for sheet, required_columns in REQUIRED_COLUMNS.items():

            if sheet not in excel_file.sheet_names:
                errors.append(f"Missing sheet: {sheet}")
                continue

            df = pd.read_excel(excel_file, sheet_name=sheet)

            missing_columns = [col for col in required_columns if col not in df.columns]

            if missing_columns:
                errors.append(
                    f"{sheet}: Missing columns: " + ", ".join(missing_columns)
                )
                continue

            if df.empty:
                errors.append(f"{sheet}: Sheet contains no records")
                continue

            datasets[sheet] = df

    except Exception as e:
        errors.append(f"Unable to read Excel workbook: {e}")

    return len(errors) == 0, errors, datasets

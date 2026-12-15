import pandas as pd


def calculate_kpis(datasets):
    """Calculate financial KPIs from validated banking data."""

    customers = datasets["Customer_Details"]
    loans = datasets["Loan_Applications"]
    repayments = datasets["Repayment_History"]

    total_customers = customers["Customer_ID"].nunique()
    total_loans = loans["Loan_ID"].nunique()

    total_loan_amount = pd.to_numeric(loans["Loan_Amount"], errors="coerce").sum()

    average_loan_amount = pd.to_numeric(loans["Loan_Amount"], errors="coerce").mean()

    amount_due = pd.to_numeric(repayments["Amount_Due"], errors="coerce").sum()

    amount_paid = pd.to_numeric(repayments["Amount_Paid"], errors="coerce").sum()

    outstanding_amount = amount_due - amount_paid

    overdue_days = pd.to_numeric(repayments["Overdue_Days"], errors="coerce")

    outstanding_per_record = pd.to_numeric(
        repayments["Amount_Due"], errors="coerce"
    ) - pd.to_numeric(repayments["Amount_Paid"], errors="coerce")

    overdue_loans = repayments.loc[
        (overdue_days > 0) & (outstanding_per_record > 0), "Loan_ID"
    ].nunique()

    overdue_percentage = overdue_loans / total_loans * 100 if total_loans > 0 else 0

    risk_categories = repayments["Risk_Category"].astype(str)

    high_risk_loans = repayments.loc[
        risk_categories.isin(["High Risk", "Critical Risk"]), "Loan_ID"
    ].nunique()

    return {
        "Total Customers": int(total_customers),
        "Total Loans": int(total_loans),
        "Total Loan Amount": float(total_loan_amount),
        "Average Loan Amount": float(average_loan_amount),
        "Total Amount Due": float(amount_due),
        "Total Repayments Received": float(amount_paid),
        "Total Outstanding Amount": float(outstanding_amount),
        "Overdue Account Count": int(overdue_loans),
        "Overdue Percentage": float(overdue_percentage),
        "High Risk Account Count": int(high_risk_loans),
    }


def calculate_business_insights(datasets):
    """Calculate five banking insights using Pandas."""

    loans = datasets["Loan_Applications"].copy()
    repayments = datasets["Repayment_History"].copy()
    branches = datasets["Branch_Details"].copy()

    # Convert financial columns to numeric
    loans["Loan_Amount"] = pd.to_numeric(loans["Loan_Amount"], errors="coerce")

    repayments["Outstanding_Amount"] = pd.to_numeric(
        repayments["Outstanding_Amount"], errors="coerce"
    )

    repayments["Overdue_Days"] = pd.to_numeric(
        repayments["Overdue_Days"], errors="coerce"
    )

    # Connect loans to branches
    loan_branch = loans.merge(
        branches, on="Branch_ID", how="left", validate="many_to_one"
    )

    # Connect repayments to loans
    repayment_loans = repayments.merge(
        loans[["Loan_ID", "Loan_Type", "Branch_ID"]],
        on="Loan_ID",
        how="left",
        validate="many_to_one",
    )

    # Connect repayment records to branches
    repayment_data = repayment_loans.merge(
        branches, on="Branch_ID", how="left", validate="many_to_one"
    )

    # 1. Branch with highest loan amount
    branch_loans = (
        loan_branch.groupby("Branch_Name")["Loan_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    # 2. Branch with highest outstanding amount
    branch_outstanding = (
        repayment_data.groupby("Branch_Name")["Outstanding_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    # 3. Loan type with highest high/critical risk count
    high_risk = repayment_data[
        repayment_data["Risk_Category"].isin(["High Risk", "Critical Risk"])
    ]

    risk_by_loan_type = (
        high_risk.groupby("Loan_Type").size().sort_values(ascending=False)
    )

    # 4. Region with highest loan amount
    region_loans = (
        loan_branch.groupby("Region")["Loan_Amount"].sum().sort_values(ascending=False)
    )

    # 5. City with highest overdue amount
    overdue_data = repayment_data[
        (repayment_data["Overdue_Days"] > 0)
        & (repayment_data["Outstanding_Amount"] > 0)
    ]

    overdue_by_city = (
        overdue_data.groupby("City")["Outstanding_Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    def top_result(series):
        if series.empty:
            return {"Name": "Unavailable", "Value": None}

        return {"Name": str(series.index[0]), "Value": float(series.iloc[0])}

    return {
        "Highest Loan Amount Branch": top_result(branch_loans),
        "Highest Outstanding Branch": top_result(branch_outstanding),
        "Highest Risk Loan Type": top_result(risk_by_loan_type),
        "Highest Loan Amount Region": top_result(region_loans),
        "Highest Overdue Amount City": top_result(overdue_by_city),
    }

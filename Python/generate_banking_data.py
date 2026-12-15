import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker("en_IN")

# ==========================================
# Configuration
# ==========================================

NUM_CUSTOMERS = 500
NUM_LOANS = 700
NUM_REPAYMENTS = 3000
NUM_BRANCHES = 20

# ==========================================
# Branch Details
# ==========================================

cities = [
    "Hyderabad",
    "Bengaluru",
    "Chennai",
    "Mumbai",
    "Delhi",
    "Pune",
    "Kolkata",
    "Ahmedabad",
    "Jaipur",
    "Lucknow",
]

regions = ["North", "South", "East", "West"]

branch_data = []

for i in range(1, NUM_BRANCHES + 1):
    branch_data.append(
        {
            "Branch_ID": f"BR{i:03d}",
            "Branch_Name": f"Branch_{i}",
            "City": random.choice(cities),
            "Region": random.choice(regions),
        }
    )

branch_df = pd.DataFrame(branch_data)

# ==========================================
# Customer Details
# ==========================================

employment_types = ["Salaried", "Self-Employed", "Business", "Retired"]

customer_data = []

for i in range(1, NUM_CUSTOMERS + 1):
    customer_data.append(
        {
            "Customer_ID": f"CUST{i:03d}",
            "Customer_Name": fake.name(),
            "Age": random.randint(18, 70),
            "Employment_Type": random.choice(employment_types),
            "Monthly_Income": random.randint(20000, 250000),
            "City": random.choice(cities),
            "Branch_ID": random.choice(branch_df["Branch_ID"].tolist()),
        }
    )

customer_df = pd.DataFrame(customer_data)
# ==========================================
# Loan Applications
# ==========================================

loan_types = [
    "Home Loan",
    "Personal Loan",
    "Vehicle Loan",
    "Education Loan",
    "Business Loan",
]

loan_statuses = ["Approved", "Rejected", "Pending"]

loan_data = []

customer_ids = customer_df["Customer_ID"].tolist()
branch_ids = branch_df["Branch_ID"].tolist()

for i in range(1, NUM_LOANS + 1):

    customer_id = random.choice(customer_ids)

    loan_amount = random.randint(50000, 5000000)

    interest_rate = round(random.uniform(7.0, 15.0), 2)

    tenure = random.choice([12, 24, 36, 60, 120, 180, 240])

    monthly_rate = interest_rate / 12 / 100

    emi = (loan_amount * monthly_rate * ((1 + monthly_rate) ** tenure)) / (
        ((1 + monthly_rate) ** tenure) - 1
    )

    loan_data.append(
        {
            "Loan_ID": f"LOAN{i:03d}",
            "Customer_ID": customer_id,
            "Loan_Type": random.choice(loan_types),
            "Loan_Amount": loan_amount,
            "Interest_Rate": interest_rate,
            "Loan_Tenure_Months": tenure,
            "EMI_Amount": round(emi, 2),
            "Application_Date": fake.date_between(start_date="-3y", end_date="today"),
            "Loan_Status": random.choice(loan_statuses),
            "Branch_ID": random.choice(branch_ids),
        }
    )

loan_df = pd.DataFrame(loan_data)
# ==========================================
# Repayment History
# ==========================================

payment_statuses = ["Paid", "Pending", "Partial", "Overdue"]

loan_ids = loan_df["Loan_ID"].tolist()

repayment_data = []

for i in range(1, NUM_REPAYMENTS + 1):

    loan_id = random.choice(loan_ids)

    amount_due = random.randint(3000, 50000)

    status = random.choice(payment_statuses)

    if status == "Paid":
        amount_paid = amount_due

    elif status == "Partial":
        amount_paid = round(amount_due * random.uniform(0.30, 0.90), 2)

    elif status == "Pending":
        amount_paid = 0

    else:  # Overdue
        amount_paid = round(amount_due * random.uniform(0.00, 0.50), 2)

    due_date = fake.date_between(start_date="-2y", end_date="today")

    if status == "Paid":
        payment_date = due_date

    elif status == "Partial":
        payment_date = due_date + pd.Timedelta(days=random.randint(1, 15))

    elif status == "Overdue":
        payment_date = due_date + pd.Timedelta(days=random.randint(16, 90))

    else:  # Pending
        payment_date = pd.NaT

    repayment_data.append(
        {
            "Repayment_ID": f"REP{i:04d}",
            "Loan_ID": loan_id,
            "Due_Date": due_date,
            "Payment_Date": payment_date,
            "Amount_Due": amount_due,
            "Amount_Paid": amount_paid,
            "Payment_Status": status,
        }
    )

repayment_df = pd.DataFrame(repayment_data)

# ==========================================
# Introduce Data Quality Issues
# ==========================================

# 1. Missing Values

customer_df.loc[10, "Monthly_Income"] = None
customer_df.loc[25, "Age"] = None

loan_df.loc[15, "Interest_Rate"] = None
loan_df.loc[30, "Loan_Status"] = None


# 2. Duplicate Customer Records

duplicate_customer = customer_df.iloc[[5]].copy()

customer_df = pd.concat([customer_df, duplicate_customer], ignore_index=True)


# 3. Invalid Ages

customer_df.loc[40, "Age"] = 150
customer_df.loc[50, "Age"] = -5


# 4. Unusual Income Values

customer_df.loc[60, "Monthly_Income"] = -5000
customer_df.loc[70, "Monthly_Income"] = 99999999


# 5. Inconsistent Status Labels

repayment_df.loc[0, "Payment_Status"] = "paid"
repayment_df.loc[1, "Payment_Status"] = "PAID"
repayment_df.loc[2, "Payment_Status"] = "Paid"

repayment_df.loc[3, "Payment_Status"] = "overdue"
repayment_df.loc[4, "Payment_Status"] = "OVERDUE"


# 6. Inconsistent Employment Type Labels

customer_df.loc[80, "Employment_Type"] = "private"
customer_df.loc[81, "Employment_Type"] = "PRIVATE"
customer_df.loc[82, "Employment_Type"] = "Private"


# 7. Inconsistent Date Formats

loan_df.loc[0, "Application_Date"] = "01/01/2025"
loan_df.loc[1, "Application_Date"] = "2025-01-01"
loan_df.loc[2, "Application_Date"] = "Jan-01-2025"


# 8. Missing Payment Dates

repayment_df.loc[10, "Payment_Date"] = pd.NaT
repayment_df.loc[20, "Payment_Date"] = pd.NaT


# ==========================================
# Export to Excel Workbook
# ==========================================

output_file = "Banking_Risk_Analysis_Raw.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    customer_df.to_excel(writer, sheet_name="Customer_Details", index=False)

    loan_df.to_excel(writer, sheet_name="Loan_Applications", index=False)

    repayment_df.to_excel(writer, sheet_name="Repayment_History", index=False)

    branch_df.to_excel(writer, sheet_name="Branch_Details", index=False)


print("\nData quality issues inserted successfully.")
print(f"\nExcel workbook created successfully: {output_file}")
print("\n===== CUSTOMER DETAILS =====")
print(customer_df.head())

print("\n===== BRANCH DETAILS =====")
print(branch_df.head())

print("\n===== LOAN APPLICATIONS =====")
print(loan_df.head())
print("\nCounts:")
print("Customers:", len(customer_df))
print("Branches:", len(branch_df))
print("Loans:", len(loan_df))
print("Repayments:", len(repayment_df))

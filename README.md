# Banking Financial Risk Analytics

**End-to-End Banking Risk Analytics and AI-Powered Management Reporting**  
**Author:** Makam Girish

## Project Overview

This project combines **banking data analytics** with a **local generative AI reporting application**. It designs a fictional banking dataset, generates and cleans it, and builds a three-page Power BI report. The same final Excel workbook powers a Streamlit application for validation, KPI calculation, financial questions, evidence-based insights, and downloadable Word management reports.

**End-to-end workflow:**

1. Generative AI dataset design and data dictionary
2. Python synthetic dataset generation
3. Raw Excel workbook with intentionally introduced quality issues
4. Excel cleaning, analysis, and risk classification
5. Power BI model, KPIs, three dashboard pages, and business insights
6. Streamlit upload of the **same final cleaned workbook**
7. Python/Pandas financial calculations and branch/loan insights
8. Ollama executive summary, Q&A, and recommendations
9. Downloadable Word management report
10. GitHub documentation and version control

> **Important:** All banking records are synthetic. Loan amounts are application amounts, not confirmed disbursements. Outstanding repayment balances are not necessarily remaining loan principal. Overdue risk flags are not proof of default.

## Business Problem and Objectives

Banking managers need a consolidated view of loan applications, repayment collections, outstanding installment amounts, and overdue risk. This project demonstrates how to prepare related datasets, identify quality problems, build interactive dashboards, and convert calculated results into management-friendly reports.

Objectives:
- Maintain a traceable data flow from Python to Excel to Power BI to Streamlit.
- Validate identifiers, relationships, financial fields, and repayment categories.
- Track loan portfolio distribution by branch, region, category, and customer segment.
- Measure repayments, unpaid balances, and overdue accounts.
- Generate explanations and recommendations from Python-calculated facts rather than asking AI to invent financial metrics.
- Package source code, data, dashboards, reports, and evidence in one GitHub repository.

## Technology Stack

| Tool | Use |
|---|---|
| Generative AI | Synthetic dataset design and documentation |
| Python 3.12 | Dataset generation and financial calculations |
| Pandas, NumPy, Faker, openpyxl | Data generation, transformations, Excel I/O |
| Microsoft Excel / Excel Online | Cleaning, formulas, summaries, and validation |
| Power BI Desktop and DAX | Data modeling, KPIs, interactive reports |
| Streamlit | Local web application |
| Ollama | Local AI executive summary, Q&A, and recommendations |
| python-docx | Downloadable Word management report |
| Git and GitHub | Version control and submission |

## Repository Structure

The following is a **suggested logical layout**. The folder layout below is illustrative. Keep your current application directory name when running the commands.

```text
Banking-Financial-Risk-Analytics/
├── Data_Analytics/
│   ├── Python/
│   │   └── generate_banking_data.py
│   ├── Excel/
│   │   ├── Banking_Risk_Analysis_Raw.xlsx
│   │   └── Banking_Risk_Analysis_Final.xlsx
│   ├── PowerBI/
│   │   └── Banking_Risk_Dashboard.pbix
│   └── Documentation/
│       ├── AI_Dataset_Design_Prompt.md
│       ├── Data_Dictionary.md
│       ├── Data_Quality_Issues.md
│       ├── Cleaning_Log.md
│       ├── DAX_Measures.md
│       ├── Project_Requirements.md
│       ├── Business_Insights.md
│       └── Screenshots/
├── AI_Report_Generator/
│   ├── app.py
│   ├── validation.py
│   ├── analysis.py
│   ├── ai_report.py
│   ├── report_builder.py
│   ├── requirements.txt
│   ├── sample_reports/
│   └── screenshots/
├── README.md
└── .gitignore
```

---

# Data Preparation, Excel Analysis and Power BI

## Analytics Workflow

### Synthetic Dataset Design and Python Generation

The AI design prompt specifies four connected synthetic datasets, their columns, data types, allowed values, and relationship rules. Python generates the raw workbook and intentionally inserts data-quality issues for Excel cleaning exercises.

| Excel sheet | Target records | Required columns |
|---|---:|---|
| `Customer_Details` | 500 | Customer_ID, Customer_Name, Age, Employment_Type, Monthly_Income, City, Branch_ID |
| `Loan_Applications` | 700 | Loan_ID, Customer_ID, Loan_Type, Loan_Amount, Interest_Rate, Loan_Tenure_Months, EMI_Amount, Application_Date, Loan_Status, Branch_ID |
| `Repayment_History` | 3,000 | Repayment_ID, Loan_ID, Due_Date, Payment_Date, Amount_Due, Amount_Paid, Payment_Status |
| `Branch_Details` | 20 | Branch_ID, Branch_Name, City, Region |

**Identifiers and relationships:**
- `Customer_ID` uniquely identifies customers and links to `Loan_Applications`.
- `Loan_ID` uniquely identifies loans and links to `Repayment_History`.
- `Repayment_ID` uniquely identifies repayment records.
- `Branch_ID` uniquely identifies branches and links to customer and loan records.
- Customers may have multiple loans; loans may have multiple repayment records.

**Intentional raw-data issues:** missing values, duplicate customer record, invalid ages, negative/extreme income, inconsistent employment and payment-status labels, and mixed application-date formats. These issues should be documented and resolved or explicitly explained in the final workbook.

**Main output:** `Banking_Risk_Analysis_Raw.xlsx` with four sheets. Preserve this raw file for comparison.

### Excel Cleaning and Financial Preparation

The raw workbook is cleaned and enriched in Excel Online:

- **Customer cleaning:** Remove duplicate customer IDs, handle missing/invalid ages and income, standardize employment/city text, and log decisions.
- **Loan portfolio:** Calculate total, average, and maximum loan application amounts; Approved/Rejected/Pending counts; and customers with multiple loans.
- **Repayment analysis:** Calculate total due, total paid, outstanding amount, overdue days, and payment categories.
- **Risk categorization:** Use overdue days and the required risk thresholds; apply formulas, lookup support, and conditional formatting.
- **Final workbook:** Check relationships, types, dates, status values, calculations, and summaries; maintain a cleaning log.

| Overdue days | Risk category |
|---|---|
| 0 | Low Risk |
| 1-30 | Medium Risk |
| 31-60 | High Risk |
| >60 | Critical Risk |

**Main output:** `Banking_Risk_Analysis_Final.xlsx` containing the cleaned core sheets and relevant analysis/supporting sheets. Power BI and application must use this final workbook, not a regenerated dataset.

**Critical data checks:** A valid repayment should be linked to an appropriate loan and realistic dates; future due dates should not be counted as overdue; overdue days should not be negative; and late/partial/unpaid status logic must be internally consistent. Record any corrections in the cleaning log.

### Power BI Dashboard

Import the four core sheets from the final workbook. Use an unambiguous one-to-many model linking customers to loans, loans to repayments, and branches to loans. Avoid simultaneously activating multiple branch paths that produce ambiguous filters.

**Required DAX KPIs:**

1. Total Customers
2. Total Loans
3. Total Loan Amount
4. Total Outstanding Amount
5. Total Repayments Received
6. Average Loan Amount
7. Overdue Account Count
8. Overdue %
9. High Risk Account Count

**Three report pages:**

| Page | Contents |
|---|---|
| Executive Financial Overview | Customer/loan/financial KPI cards, application status, region loan amounts, loan trend, slicers |
| Loan Portfolio Analysis | Loan value and volume by category, branch loan and outstanding amounts, overdue amount by city, customer segment analysis |
| Repayment and Risk Analysis | Collections trend, overdue accounts, outstanding amounts, risk distribution, loan type vs risk, overdue repayment details, slicers |

The overdue repayment details table filters to `Outstanding_Amount > 0` and `Overdue_Days > 0`. Multiple rows per loan are valid because repayments are recorded individually.

**Main output:** `Banking_Risk_Dashboard.pbix`, screenshots of three report pages and the data model, and at least five data-backed insights with recommendations.

### Business Findings

The following values were calculated from a previously shared workbook named `Banking_Risk_Analysis_Raw 4.xlsx`. They are **reference results**, not independently verified final Power BI figures. Confirm them against the final cleaned workbook before publication.

| Metric | Reference value |
|---|---:|
| Customers | 500 |
| Loan applications | 700 |
| Total loan application amount | INR 1,786,441,302 |
| Total repayment collections | INR 36,386,533.06 |
| Outstanding repayment amount | INR 43,037,713.94 |
| Distinct overdue loans | 679 |
| Overdue loans / all applications | 97.00% |
| Distinct loans with High/Critical repayment records | 596 |

Five descriptive findings from that source workbook:

1. **Branch_7** has the highest loan application value: INR 122,545,074.
2. **Branch_7** has the highest outstanding repayment balance: INR 2,692,380.07.
3. **Business Loan** has the most High/Critical repayment records: 300 records.
4. **West** has the highest loan application value: INR 754,273,771.
5. **Jaipur** has the highest overdue unpaid amount by loan-branch city: INR 6,737,659.60.

See `Business_Insights.md` for interpretation, recommendations, and limitations. The unusually high overdue percentage reflects the synthetic data and a denominator that includes all loan applications; it is **not a real-world delinquency rate**.

### GitHub and Documentation

- Publish Python code, raw and final Excel workbooks, Power BI file, AI prompt, data dictionary, data-quality notes, cleaning log, insights, and screenshots.
- Use meaningful Git commits.
- Create a documentation branch, open a pull request, and merge it into the main branch.
- Maintain this README with execution instructions, report descriptions, KPIs, and evidence.
- Exclude secrets, virtual environments, caches, and unintended private data.

---

# AI-Powered Financial Analysis and Report Generator

## Application Features

The application uses the **same final cleaned Excel workbook** produced during data preparation. No replacement banking dataset is generated.

| Feature | Implementation |
|---|---|
| Excel Upload and Validation | `validation.py` checks required sheets, columns, and nonempty data; `app.py` shows counts and previews |
| Financial KPI Calculations | `analysis.py` computes metrics with Pandas |
| AI Executive Summary | `ai_report.py` sends Python-calculated KPIs to Ollama for explanation |
| Natural Language Q&A | Users ask questions; the model is instructed to use supplied KPI evidence and decline unsupported claims |
| AI Insights and Recommendations | Python calculates five branch/region/loan/city findings; Ollama explains and recommends actions |
| Management Report Generation | `report_builder.py` creates a downloadable Word report containing KPIs, summary, findings, recommendations, risk rules, and conclusion |

**Potential future enhancements:** anomaly detection, what-if scenario analysis, and reporting-period comparisons.

## Application Setup (Windows PowerShell)

### Prerequisites

- Python **3.12**
- Ollama installed and running with a downloaded model
- The final Excel workbook from the data-preparation workflow
- VS Code or another Python editor

### 1. Open the application directory

From the repository root:

```powershell
cd .\Part_2_AI_Report_Generator
```

### 2. Create and activate a virtual environment

A short path avoids the Windows **WinError 206** installation problem encountered with Streamlit inside a deeply nested OneDrive directory:

```powershell
py -3.12 -m venv C:\banking_venv
C:\banking_venv\Scripts\Activate.ps1
```

If `C:\` is not writable, choose a short writable path such as `C:\Users\girishm\banking_venv`.

### 3. Install dependencies

```powershell
python -m pip install streamlit pandas openpyxl ollama python-docx matplotlib
```

If `requirements.txt` is present and maintained:

```powershell
python -m pip install -r requirements.txt
```

### 4. Verify Ollama

```powershell
ollama list
```

The example AI functions default to `llama3.2:3b`. Use the **exact model name installed on your machine**; change the `model` defaults in `ai_report.py` if needed. The Ollama service must be running.

### 5. Start Streamlit

```powershell
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501).

## Using the Application

1. Upload `Banking_Risk_Analysis_Final.xlsx`.
2. Confirm the four required sheets validate and review the dataset previews.
3. Review the Python-calculated financial KPI cards and summary table.
4. Click **Generate AI Summary** and review the output for unsupported statements.
5. Enter a financial question and click **Get AI Answer**.
6. Click **Generate Business Insights** to calculate five findings and request recommendations.
7. Click **Generate Management Report**.
8. Download `Banking_Financial_Management_Report.docx` and verify its contents.

### KPI Definitions

- **Total Customers:** Unique Customer_ID values.
- **Total Loans:** Unique Loan_ID values.
- **Total Loan Amount:** Sum of loan application amounts.
- **Average Loan Amount:** Mean loan application amount.
- **Total Amount Due:** Sum of Amount_Due.
- **Total Repayments Received:** Sum of Amount_Paid.
- **Total Outstanding Amount:** Total due minus total paid.
- **Overdue Account Count:** Distinct Loan_ID values with overdue days > 0 and unpaid amount > 0.
- **Overdue Percentage:** Overdue account count divided by all loan applications, multiplied by 100; this is **not** an approved-loan delinquency rate.
- **High Risk Account Count:** Distinct loans with High or Critical Risk repayment records.

### AI Design and Limitations

Python calculates financial amounts and the five business findings. Ollama produces narrative summaries, Q&A text, and recommendations. The current question-answering implementation receives aggregate KPIs, so it **cannot reliably answer arbitrary branch-level, city-level, or monthly-trend questions** without additional Python-calculated context. Prompt instructions alone do not guarantee factual correctness; manually compare AI output with the calculated values.

### Word Report Contents

- Report title and generation timestamp
- AI executive financial summary
- Financial KPI table
- Five Python-calculated business findings
- AI management recommendations
- Overdue-day risk classification table and caveats
- Conclusion

---

# Testing and Validation

## Analytics Checks

- [ ] Raw and final workbooks are separate and contain required sheets.
- [ ] All parent-table identifiers are unique; foreign keys are valid.
- [ ] Cleaning decisions are documented.
- [ ] Loan and repayment calculations match source records.
- [ ] Date and payment-category logic are consistent.
- [ ] Nine Power BI measures agree with Excel where definitions match.
- [ ] Three dashboard pages and slicers work correctly.
- [ ] Five management insights cite actual values.

## Application Checks

- [ ] Valid Excel upload displays counts and previews.
- [ ] Missing sheets/columns, empty sheets, and unreadable files show clear errors.
- [ ] KPI values match the final workbook and Power BI.
- [ ] AI summary does not invent financial numbers.
- [ ] At least five management questions are tested, including an unsupported one such as **“What is the bank's net profit?”**
- [ ] Five Python-calculated findings and recommendations display correctly.
- [ ] A DOCX report downloads and opens with all required sections.
- [ ] Changing the uploaded workbook clears prior AI summaries, answers, recommendations, and report bytes.
- [ ] Application screenshots and a sample report are retained as evidence.

## Known Data and Model Limitations

- The synthetic generator may produce repayment records for non-approved applications or inconsistent application, due, and payment dates. These must be reviewed before using results for operational conclusions.
- Date-dependent `TODAY()` formulas can change overdue results when recalculated; a documented as-of date improves reproducibility.
- The initial Streamlit validator checks workbook structure, not every financial or relationship rule.
- A high-risk repayment category is an analytical flag, not proof of default.
- AI output requires evidence checks before publication.

# Submission Checklist

- [ ] analytics process Python dataset generator
- [ ] AI dataset prompt and data dictionary
- [ ] Raw and final Excel workbooks
- [ ] Data-quality issue notes and cleaning log
- [ ] Power BI PBIX and screenshots
- [ ] analytics process business insights and recommendations
- [ ] application five Python source files
- [ ] application `requirements.txt`
- [ ] Streamlit screenshots and Q&A testing evidence
- [ ] Sample Word management report
- [ ] README and supporting documentation
- [ ] Meaningful Git commits, documentation branch, pull request, and merge
- [ ] No secrets or virtual environments committed

## Project Status

The development walkthrough reported **Power BI dashboard/documentation work** and **AI reporting application features** completed. Full code audit, data reconciliation against the final workbook, regression testing, and GitHub submission should be verified separately before marking the entire capstone submitted.

#   B a n k i n g - F i n a n c i a l - R i s k - A n a l y t i c s 
 
 
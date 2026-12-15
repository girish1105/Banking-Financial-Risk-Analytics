# Banking Financial Risk Analytics
## Business Insights and Management Recommendations

**Prepared by:** Makam Girish  
**Report:** Banking_Risk_Dashboard.pbix  
**Analysis date:** 14 December 2026  
**Data basis:** Figures calculated from the provided `Banking_Risk_Analysis_Raw 4.xlsx` workbook, cross-checked against the three Power BI screenshots. The final cleaned workbook and PBIX were not provided, so detailed figures are **source-workbook results**, not independently verified final-model outputs. All figures refer to a fictional dataset.

## Executive summary

| Metric | Value |
|---|---:|
| Customers | 500 |
| Loan applications | 700 |
| Total loan application amount | INR 1,786,441,302 (1.79 billion) |
| Average loan application amount | INR 2,552,059.00 |
| Repayment collections | INR 36,386,533.06 (36.39 million) |
| Outstanding repayment amount | INR 43,037,713.94 (43.04 million) |
| Distinct loans with overdue unpaid repayments | 679 |
| Overdue loans / all applications | 97.00% |
| Distinct loans with High or Critical risk repayment records | 596 |

The executive and risk KPI figures agree with the displayed Power BI cards to their visible precision. **Caution:** The 97% overdue figure uses all 700 applications as denominator, including non-approved applications; it should not be presented as a real-world bank delinquency rate.

## Insight 1: Branch_7 leads loan application value

`Branch_7` has the highest total loan application value, **INR 122,545,074**, or **6.86%** of the INR 1.786 billion application portfolio. `Branch_6` follows at INR 118,238,731 and `Branch_11` at INR 112,291,674.

**Management recommendation:** Monitor concentration and compare the branch's approved-loan exposure, repayment collections, and overdue amounts with peer branches. High application volume alone is not evidence of stronger credit performance.

## Insight 2: Branch_7 also has the largest outstanding repayment balance

`Branch_7` has **INR 2,692,380.07** in outstanding repayment amounts, narrowly ahead of `Branch_19` (**INR 2,685,947.59**) and `Branch_6` (**INR 2,670,555.45**). These are unpaid installment balances, not outstanding loan principal.

**Management recommendation:** Review the overdue portion of these balances and prioritize genuine arrears for collection follow-up. The difference between the first two branches is small, so avoid treating their rankings as a material performance gap.

## Insight 3: Business Loans have the largest number of higher-risk repayment records

Among repayment records labeled **High Risk** or **Critical Risk**, Business Loans account for **300 records**, followed by Personal Loans (**297**), Vehicle Loans (**270**), Education Loans (**248**), and Home Loans (**239**). These are **repayment-record counts**, not distinct borrowers or defaults.

**Management recommendation:** Review the distribution and rate of higher-risk repayments within each loan category, not just the absolute count. Use a consistent reporting date and verify the overdue-day calculation before taking credit-policy decisions.

## Insight 4: West region has the highest application value

The **West** region accounts for **INR 754,273,771**, approximately **42.22%** of total loan application value. South contributes INR 455,915,184; East INR 418,689,742; and North INR 157,562,605.

**Management recommendation:** Track concentration by region and compare approved-loan amounts and repayment performance. Note that region values are the labels in the synthetic Branch_Details table; they do not necessarily correspond to actual Indian geographic regions.

## Insight 5: Jaipur has the largest overdue unpaid installment amount by branch city

Grouping unpaid repayments with `Overdue_Days > 0` and `Outstanding_Amount > 0` by the **loan branch's city**, Jaipur has **INR 6,737,659.60**, followed by Chennai (**INR 6,213,436.45**) and Ahmedabad (**INR 6,207,099.30**).

**Management recommendation:** Review overdue cases in Jaipur and compare them with the number and value of loans handled there. This is a branch-city result, not necessarily a customer-residence result.

## Additional risk observations

| Repayment-level risk category | Records | Share of 3,000 repayments |
|---|---:|---:|
| Low Risk | 750 | 25.00% |
| Medium Risk | 896 | 29.87% |
| High Risk | 390 | 13.00% |
| Critical Risk | 964 | 32.13% |

The **High + Critical** categories together contain **1,354 repayment records (45.13%)**. The dashboard also shows **596 distinct loans** with at least one such repayment record. These are different measures and must not be confused.

## Data-quality and interpretation limitations

1. The supplied workbook is labeled **Raw**, although it contains several analysis and cleaning sheets. The separate final workbook was not available for independent reconciliation.
2. Some repayment records refer to rejected or pending loan applications, and some repayment dates precede loan application dates. These synthetic-data inconsistencies need correction or explicit exclusion for operational banking conclusions.
3. Some payment dates extend into 2027, beyond the December 2026 reporting date; date-based trends require an as-of-date filter.
4. The `Payment_Category` calculation classifies no rows as `Overdue` in the workbook summary. Overdue analysis instead uses `Overdue_Days > 0` and unpaid balances; the category formula should be corrected.
5. The overdue-day formula for unpaid installments uses `TODAY()`, so risk metrics can change when the workbook recalculates. Fix and document an as-of date for reproducible reporting.
6. Loan amount measures represent **applications**, not confirmed disbursements. Outstanding amount represents **unpaid repayment installments**, not the remaining loan principal.
7. The data is synthetic and risk labels are analytical flags, **not evidence of default**.

## Conclusion

The three Power BI pages demonstrate loan application concentration, outstanding installment exposure, collections, and repayment risk across branches, cities, regions, and loan types. The strongest descriptive findings in the provided source data are the leading exposure at Branch_7, the West region's share of application value, and Jaipur's overdue installment amount. Before presenting these as validated final dashboard results, reconcile the final Excel workbook, date logic, and repayment classifications with the PBIX model.

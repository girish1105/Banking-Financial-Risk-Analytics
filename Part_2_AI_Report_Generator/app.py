import streamlit as st
import pandas as pd
import hashlib
from ai_report import (
    generate_ai_summary,
    answer_financial_question,
    generate_business_recommendations,
)
from analysis import calculate_kpis, calculate_business_insights
from validation import validate_workbook
from report_builder import generate_management_report

# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Banking Financial Risk Analytics", page_icon="🏦", layout="wide"
)

st.title("🏦 Banking Financial Risk Analytics")
st.subheader("AI-Powered Financial Analysis & Report Generator")

st.write(
    "Upload the cleaned banking Excel workbook "
    "to validate and analyze financial data."
)


# ==========================================
# Q17 - Excel Upload and Validation
# ==========================================

uploaded_file = st.file_uploader("Upload Banking Excel Workbook", type=["xlsx"])

if uploaded_file is not None:
    workbook_hash = hashlib.sha256(uploaded_file.getvalue()).hexdigest()

    if st.session_state.get("workbook_hash") != workbook_hash:

        for key in [
            "ai_summary",
            "qa_answer",
            "business_insights",
            "business_recommendations",
            "management_report",
        ]:
            st.session_state.pop(key, None)

        st.session_state["workbook_hash"] = workbook_hash

    is_valid, errors, datasets = validate_workbook(uploaded_file)

    if is_valid:

        st.success("Excel workbook validated successfully!")

        st.subheader("Dataset Summary")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Customers", len(datasets["Customer_Details"]))

        with col2:
            st.metric("Loans", len(datasets["Loan_Applications"]))

        with col3:
            st.metric("Repayments", len(datasets["Repayment_History"]))

        with col4:
            st.metric("Branches", len(datasets["Branch_Details"]))

        st.subheader("Dataset Preview")

        selected_sheet = st.selectbox("Select Sheet", list(datasets.keys()))

        st.dataframe(datasets[selected_sheet].head(10), use_container_width=True)

        # ==========================================
        # Q18 - Financial KPI Calculations
        # ==========================================

        st.divider()
        st.subheader("Financial KPI Analysis")

        try:

            kpis = calculate_kpis(datasets)

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric("Total Loan Amount", f"₹{kpis['Total Loan Amount']:,.2f}")

                st.metric("Average Loan Amount", f"₹{kpis['Average Loan Amount']:,.2f}")

            with col2:

                st.metric(
                    "Total Repayments Received",
                    f"₹{kpis['Total Repayments Received']:,.2f}",
                )

                st.metric(
                    "Total Outstanding Amount",
                    f"₹{kpis['Total Outstanding Amount']:,.2f}",
                )

            with col3:

                st.metric("Overdue Account Count", kpis["Overdue Account Count"])

                st.metric("Overdue Percentage", f"{kpis['Overdue Percentage']:.2f}%")

            st.subheader("Complete KPI Summary")

            kpi_df = pd.DataFrame(list(kpis.items()), columns=["KPI", "Value"])

            st.dataframe(kpi_df, use_container_width=True, hide_index=True)

            # ==========================================
            # Q19 - Generative AI Integration
            # ==========================================

            st.divider()

            st.subheader("AI-Powered Executive Summary")

            st.write(
                "Generate an AI-powered financial summary "
                "based on the calculated banking KPIs."
            )

            if st.button("Generate AI Summary"):

                with st.spinner("Generating financial summary..."):

                    try:

                        ai_summary = generate_ai_summary(kpis)

                        st.session_state["ai_summary"] = ai_summary

                    except Exception as error:

                        st.error(f"AI summary generation failed: {error}")

            if "ai_summary" in st.session_state:

                st.markdown(st.session_state["ai_summary"])
            # ==========================================
            # Q20 - Natural Language Financial Q&A
            # ==========================================

            st.divider()
            st.subheader("Ask Financial Questions")

            question = st.text_input(
                "Enter your financial question",
                placeholder="What is the total outstanding amount?",
            )

            if st.button("Get AI Answer"):

                if not question.strip():
                    st.warning("Please enter a question.")

                else:
                    with st.spinner("Analyzing your question..."):

                        try:
                            answer = answer_financial_question(question, kpis)

                            st.session_state["qa_answer"] = answer

                        except Exception as error:
                            st.error(f"Unable to generate answer: {error}")

            if "qa_answer" in st.session_state:
                st.markdown(st.session_state["qa_answer"])

            # ==========================================
            # Q21 - AI Insights and Recommendations
            # ==========================================

            st.divider()
            st.subheader("AI Business Insights and Recommendations")

            st.write(
                "Generate five business insights and "
                "management recommendations using the "
                "uploaded banking dataset."
            )

            if st.button("Generate Business Insights"):

                with st.spinner(
                    "Calculating insights and generating recommendations..."
                ):

                    try:
                        insights = calculate_business_insights(datasets)

                        st.session_state["business_insights"] = insights

                        recommendations = generate_business_recommendations(insights)

                        st.session_state["business_recommendations"] = recommendations

                    except Exception as error:

                        st.error(f"Business insight generation failed: {error}")

            if "business_insights" in st.session_state:

                st.subheader("Python-Calculated Findings")

                st.json(st.session_state["business_insights"])

            if "business_recommendations" in st.session_state:

                st.subheader("AI Management Recommendations")

                st.markdown(st.session_state["business_recommendations"])

            # ==========================================
            # Q22 - Management Report Generation
            # ==========================================

            st.divider()

            st.subheader("Management Report Generator")

            st.write(
                "Generate and download a professional "
                "Word management report containing "
                "financial KPIs, AI summaries, business "
                "insights, and recommendations."
            )

            report_ready = all(
                [
                    "ai_summary" in st.session_state,
                    "business_insights" in st.session_state,
                    "business_recommendations" in st.session_state,
                ]
            )

            if not report_ready:

                st.info(
                    "Generate the AI Executive Summary " "and Business Insights first."
                )

            else:

                if st.button("Generate Management Report"):

                    try:

                        report_bytes = generate_management_report(
                            kpis=kpis,
                            ai_summary=st.session_state["ai_summary"],
                            insights=st.session_state["business_insights"],
                            recommendations=st.session_state[
                                "business_recommendations"
                            ],
                        )

                        st.session_state["management_report"] = report_bytes

                        st.success("Management report generated successfully!")

                    except Exception as error:

                        st.error(f"Report generation failed: {error}")

                if "management_report" in st.session_state:

                    st.download_button(
                        label="Download Management Report",
                        data=st.session_state["management_report"],
                        file_name="Banking_Financial_Management_Report.docx",
                        mime=(
                            "application/vnd.openxmlformats-officedocument."
                            "wordprocessingml.document"
                        ),
                    )

        except (KeyError, ValueError, TypeError) as error:

            st.error(f"KPI calculation failed: {error}")

    else:

        st.error("Workbook validation failed.")

        for error in errors:

            st.warning(error)

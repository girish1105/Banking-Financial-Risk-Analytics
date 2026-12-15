import ollama


def generate_ai_summary(kpis, model="llama3.2:3b"):
    """Generate a financial summary using verified Python KPIs."""

    kpi_text = "\n".join(
        f"{key}: {value:,.2f}" if isinstance(value, float) else f"{key}: {value}"
        for key, value in kpis.items()
    )

    prompt = f"""
You are a banking financial analytics assistant.

Analyze the following financial KPIs:

{kpi_text}

Instructions:
1. Write a professional executive financial summary.
2. Explain loan portfolio performance.
3. Discuss repayment collections and outstanding amounts.
4. Highlight overdue and high-risk accounts.
5. Provide practical management recommendations.
6. Use only the supplied financial figures.
7. Do not invent numbers, percentages, or trends.
8. Do not claim that risk categories prove customer default.
9. If information is insufficient, state that clearly.

Keep the response structured and easy to understand.
"""

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a financial analytics assistant. "
                    "Use only supplied data. Never fabricate figures."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )

    return response["message"]["content"]


def answer_financial_question(question, kpis, model="llama3.2:3b"):
    """Answer financial questions using verified KPI values."""

    kpi_text = "\n".join(
        f"{key}: {value:,.2f}" if isinstance(value, float) else f"{key}: {value}"
        for key, value in kpis.items()
    )

    prompt = f"""
You are a banking financial analytics assistant.

Available verified financial data:

{kpi_text}

User Question:
{question}

Instructions:
1. Answer using only the provided financial data.
2. Do not invent numbers, branch names, dates, or trends.
3. If the question cannot be answered from the available
   data, clearly say that the information is unavailable.
4. Keep the answer clear, professional, and concise.
5. Do not treat risk categories as proof of default.
"""

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You answer banking questions using verified "
                    "financial data only. Never invent figures."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )

    return response["message"]["content"]


def generate_business_recommendations(insights, model="llama3.2:3b"):
    """Generate recommendations from calculated business insights."""

    import json

    insights_text = json.dumps(insights, indent=2, ensure_ascii=False)

    prompt = f"""
You are a banking financial risk analytics assistant.

The following business insights were calculated using Python
from a synthetic banking dataset:

{insights_text}

Generate a professional management analysis.

Requirements:

1. Explain all five calculated findings.
2. Provide one practical management recommendation
   for each finding.
3. Use only the supplied figures and entity names.
4. Do not invent additional amounts, percentages,
   branches, dates, or trends.
5. Explain that high-risk repayment records are
   indicators, not confirmed defaults.
6. Explain that outstanding repayment balances are
   not necessarily outstanding loan principal.
7. Clearly identify any unavailable information.
8. Use concise, professional language.

Structure the response with five numbered headings.
Under each heading include:
- Finding
- Business interpretation
- Management recommendation

Do not add unsupported financial claims.
"""

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a banking analytics assistant. "
                    "Explain only Python-calculated findings. "
                    "Never invent financial figures."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    )

    return response["message"]["content"]

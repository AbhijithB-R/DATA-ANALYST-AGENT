from ollama import chat


def generate_report(
    column,
    stats,
    correlations=None
):

    prompt = f"""
You are a Senior Data Analyst.

Dataset Column:
{column}

Statistics:
{stats}

Correlation Information:
{correlations}

Tasks:

1. Executive Summary

2. Explain the Histogram

3. Explain the Boxplot

4. Statistical Findings

5. Correlation Analysis

6. Business Insights

7. Recommendations

Rules:

Correlation Guide:

0.0 to 0.3 = Weak

0.3 to 0.7 = Moderate

0.7 to 1.0 = Strong

Negative values indicate inverse relationships.

Return markdown report.
"""

    response = chat(
        model="llama3:latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
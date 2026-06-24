import os
import pandas as pd

from agents.graph_agent import (
    generate_graphs,
    generate_correlation_heatmap
)

from agents.stats_agent import analyze_column

from agents.correlation_agent import get_correlations

from agents.report_agent import generate_report

from pdf_report import create_pdf


# Create folders
os.makedirs("graphs", exist_ok=True)
os.makedirs("reports", exist_ok=True)


def main():

    print("=" * 60)
    print("InsightAI - Data Analysis Agent")
    print("=" * 60)

    # Load Dataset
    df = pd.read_excel("data/Sample - Superstore.xls")

    # Select Numeric Columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) == 0:
        print("No numeric columns found.")
        return

    print("\nDataset Loaded Successfully")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    full_report = ""
    all_graphs = []

    # -----------------------------
    # Correlation Agent
    # -----------------------------
    print("\nGenerating Correlation Analysis...")

    correlations = get_correlations(df)

    heatmap_path = generate_correlation_heatmap(df)

    if heatmap_path:
        all_graphs.append(heatmap_path)
        print("Correlation Heatmap Created")

    # -----------------------------
    # Analyze Each Numeric Column
    # -----------------------------
    for column in numeric_columns:

        print("\n" + "-" * 50)
        print(f"Analyzing Column: {column}")
        print("-" * 50)

        # Graph Agent
        print("Generating Graphs...")

        graph_paths = generate_graphs(
            df,
            column
        )

        all_graphs.extend(graph_paths)

        # Statistics Agent
        print("Calculating Statistics...")

        stats = analyze_column(
            df[column]
        )

        print("Statistics Completed")

        # Insight Agent
        print("Generating AI Report...")

        report = generate_report(
            column=column,
            stats=stats,
            correlations=correlations
        )

        # Build Final Report
        full_report += "\n\n"
        full_report += "=" * 60
        full_report += f"\nCOLUMN: {column}\n"
        full_report += "=" * 60
        full_report += "\n\n"

        full_report += report

    # -----------------------------
    # Save Markdown Report
    # -----------------------------
    markdown_path = "reports/final_report.md"

    with open(
        markdown_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(full_report)

    print("\nMarkdown Report Saved")

    # -----------------------------
    # Generate PDF
    # -----------------------------
    print("Generating PDF Report...")

    create_pdf(
        report_text=full_report,
        graph_paths=all_graphs
    )

    print("\nAnalysis Completed Successfully")

    print("\nGenerated Files:")

    print(f"Markdown Report : {markdown_path}")

    print("PDF Report      : reports/final_report.pdf")

    print("\nGenerated Graphs:")

    for graph in all_graphs:
        print(graph)


if __name__ == "__main__":
    main()
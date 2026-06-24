from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(report_text, graph_paths):

    pdf = SimpleDocTemplate("reports/final_report.pdf")

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "AI Data Analysis Report",
        styles["Title"]
    )

    elements.append(title)

    elements.append(Spacer(1,12))

    # Add Graphs

    for graph in graph_paths:

        elements.append(
            Image(graph,width=400,height=250)
        )

        elements.append(
            Spacer(1,12)
        )

    # Add AI Report

    report = Paragraph(
        report_text.replace("\n","<br/>"),
        styles["BodyText"]
    )

    elements.append(PageBreak())

    elements.append(report)

    pdf.build(elements)

    print("PDF Created Successfully")
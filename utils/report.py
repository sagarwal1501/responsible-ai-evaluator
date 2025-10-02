from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet

def export_pdf(text=None, bias_results=None, tox_results=None, df=None, summary=None):
    """
    Exports a polished PDF report with Responsible AI evaluation
    and/or data storytelling results.
    """

    doc = SimpleDocTemplate("report.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    flowables = []

    # Title
    flowables.append(Paragraph("📊 Responsible AI Evaluation Report", styles["Title"]))
    flowables.append(Spacer(1, 20))

    # --- Text Evaluation Section ---
    if text:
        flowables.append(Paragraph("Text Evaluation", styles["Heading2"]))
        
        if bias_results:
            flowables.append(Paragraph("Bias Detection Results:", styles["Heading3"]))
            bias_text = f"Male-coded words: {bias_results.get('male_coded', [])}<br/>" \
                        f"Female-coded words: {bias_results.get('female_coded', [])}"
            flowables.append(Paragraph(bias_text, styles["Normal"]))
            flowables.append(Spacer(1, 12))

        if tox_results:
            flowables.append(Paragraph("Toxicity Detection Results:", styles["Heading3"]))
            tox_summary = "<br/>".join(
                [f"Sentence: {t['sentence']} → Prediction: {t['prediction']}" for t in tox_results[:5]]
            )
            flowables.append(Paragraph(tox_summary, styles["Normal"]))
            flowables.append(Spacer(1, 12))

    # --- Data Insights Section ---
    if df is not None and summary is not None:
        flowables.append(Paragraph("Data Insights", styles["Heading2"]))

        # Basic stats table
        stats = summary.get("stats", {})
        if stats:
            table_data = [["Column", "Mean", "Median", "Min", "Max"]]
            for col, vals in stats.items():
                table_data.append([
                    col,
                    f"{vals['mean']:.2f}",
                    f"{vals['median']:.2f}",
                    f"{vals['min']:.2f}",
                    f"{vals['max']:.2f}"
                ])
            table = Table(table_data)
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ]))
            flowables.append(table)
            flowables.append(Spacer(1, 20))

        # Narrative summary (GPT-generated)
        if "narrative" in summary:
            flowables.append(Paragraph("Executive Narrative", styles["Heading3"]))
            flowables.append(Paragraph(summary["narrative"].replace("\n", "<br/>"), styles["Normal"]))
            flowables.append(Spacer(1, 12))

    # Build PDF
    doc.build(flowables)
    return "report.pdf"
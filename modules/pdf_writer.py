from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(pages, output_path):
    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()

    content = []

    for page in pages:
        linhas = page.split("\n")

        for linha in linhas:
            if linha.strip():
                content.append(Paragraph(linha, styles["BodyText"]))
                content.append(Spacer(1, 10))

        content.append(PageBreak())  # 🔥 nova página

    doc.build(content)
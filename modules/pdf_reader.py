import fitz  # PyMuPDF

def extract_text(pdf_path):
    pages = []

    doc = fitz.open(pdf_path)

    for i, page in enumerate(doc):
        text = page.get_text()

        if text.strip():  # só adiciona se tiver texto
            pages.append(text)

    doc.close()
    return pages
from modules.pdf_reader import extract_text
from modules.translator import translate
from modules.pdf_writer import create_pdf

input_pdf = "input/book.pdf"

pages = extract_text(input_pdf)

translated_pages = []

for page in pages:
    translated = translate(page)
    translated_pages.append(translated)

create_pdf(translated_pages, "output/book_translated.pdf")

print("Páginas extraídas:", len(pages))
print("Primeira página:", pages[0][:200])

print("Tradução:", translated_pages[0][:200])

if len(pages) == 0:
    print("❌ Nenhuma página foi lida. Verifique o PDF.")
    exit()

print("Tradução concluída!")
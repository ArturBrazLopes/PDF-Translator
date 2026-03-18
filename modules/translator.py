from transformers import pipeline
from langdetect import detect

translator_en_pt = pipeline(
    "translation",
    model="Helsinki-NLP/opus-mt-en-ROMANCE"
)

translator_pt_en = pipeline(
    "translation",
    model="Helsinki-NLP/opus-mt-ROMANCE-en"
)

def detect_language(text):
    try:
        return detect(text)
    except:
        return "unknown"

def translate(text):
    if not text.strip():
        return ""

    lang = detect_language(text)

    chunks = [text[i:i+300] for i in range(0, len(text), 300)]
    translated = []

    for chunk in chunks:
        if lang.startswith("pt"):
            result = translator_pt_en(chunk)
        else:
            # FORÇA PORTUGUÊS com prefixo
            chunk = ">>pt<< " + chunk
            result = translator_en_pt(chunk)

        translated.append(result[0]['translation_text'])

    return " ".join(translated)
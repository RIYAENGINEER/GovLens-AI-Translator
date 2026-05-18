from transformers import pipeline

translator_pipeline = pipeline(
    "translation",
    model="Helsinki-NLP/opus-mt-en-fr"
)

def translate_text(text: str):

    result = translator_pipeline(text)

    return result[0]["translation_text"]
from fastapi import FastAPI

from app.models.translation_models import (
    TranslationRequest,
    TranslationResponse
)

from app.services.translator import translate_text

app = FastAPI(
    title="GovLens AI Translator",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "GovLens AI Translator API Running"
    }

@app.post(
    "/translate",
    response_model=TranslationResponse
)
def translate(request: TranslationRequest):

    translated = translate_text(request.text)

    return TranslationResponse(
        translated_text=translated
    )
from fastapi import FastAPI

app = FastAPI(
    title="GovLens AI Translator",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "GovLens AI Translator API Running"
    }
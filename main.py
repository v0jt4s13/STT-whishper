import os
import tempfile
import whisper
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="STT Whisper")

# Ładowanie modelu raz przy starcie
_model_name = "base"
_model = None


def get_model(name: str = "base"):
    global _model, _model_name
    if _model is None or _model_name != name:
        _model = whisper.load_model(name)
        _model_name = name
    return _model


# Załaduj domyślny model przy starcie
@app.on_event("startup")
async def startup():
    get_model("base")


@app.get("/", response_class=HTMLResponse)
async def index():
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()


@app.post("/transcribe")
async def transcribe(
    file: UploadFile = File(...),
    model: str = Form("base"),
    language: str = Form(None),
    task: str = Form("transcribe"),
):
    allowed_models = {"tiny", "base", "small", "medium", "large"}
    if model not in allowed_models:
        raise HTTPException(status_code=400, detail=f"Nieznany model: {model}")

    suffix = os.path.splitext(file.filename or "audio.webm")[1] or ".webm"
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        whisper_model = get_model(model)
        options = {"task": task}
        if language and language != "auto":
            options["language"] = language
        result = whisper_model.transcribe(tmp_path, **options)
        return {"text": result["text"], "language": result.get("language", "")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        os.unlink(tmp_path)


app.mount("/static", StaticFiles(directory="static"), name="static")

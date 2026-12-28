from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import httpx
from app.config import settings
from app.schemas import AnalyzeRequest, DOIRequest, RewriteRequest
from app.services.documents import ALLOWED, extract_text
from app.services.similarity import compare
from app.services.ai_assessment import assess_writing
from app.services.citations import verify_doi
from app.services.writing_provider import improve_text

app = FastAPI(title=settings.app_name, version="0.3.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    return Path("app/static/index.html").read_text(encoding="utf-8")

@app.get("/api/health")
def health():
    return {"status": "ok", "version": app.version,
            "writing_provider_configured": bool(settings.writing_api_key and settings.writing_model),
            "ai_detector_status": "not_configured"}

@app.post("/api/extract")
async def extract(file: UploadFile = File(...)):
    filename = file.filename or "upload.txt"
    if Path(filename).suffix.lower() not in ALLOWED:
        raise HTTPException(415, "Supported formats: TXT, DOCX, PDF, PPTX.")
    data = await file.read(settings.max_upload_mb * 1024 * 1024 + 1)
    if len(data) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {settings.max_upload_mb} MB limit.")
    try:
        text = extract_text(filename, data)
    except Exception as exc:
        raise HTTPException(422, f"Could not extract document: {exc}") from exc
    if not text.strip():
        raise HTTPException(422, "No selectable text found. OCR is not included yet.")
    return {"filename": filename, "text": text}

@app.post("/api/analyze")
def analyze(payload: AnalyzeRequest):
    return {"similarity": compare(payload.text, payload.reference_texts),
            "ai_writing_assessment": assess_writing(payload.text)}

@app.post("/api/citations/verify")
async def citation_verify(payload: DOIRequest):
    try:
        return await verify_doi(payload.doi)
    except httpx.HTTPError as exc:
        raise HTTPException(502, "Crossref could not be reached. Please retry.") from exc

@app.post("/api/rewrite")
async def rewrite(payload: RewriteRequest):
    try:
        return await improve_text(payload.text, payload.instruction, payload.citations)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(502, "Writing provider request failed. Check provider settings and retry.") from exc

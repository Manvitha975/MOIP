from fastapi import FastAPI, UploadFile, File
import shutil
import os
from backend.services.gemini import summarize_document
from backend.services.pdf_extractor import extract_text_from_pdf
from backend.services.compliance_ai import generate_compliance_report
from backend.services.workforce_ai import workforce_chat



app = FastAPI(
    title="MOIP",
    version="1.0"
)

UPLOAD_FOLDER = "backend/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "MOIP Backend Running"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(file_path)
    summary = summarize_document(extracted_text)

    return {
    "filename": file.filename,
    "text": extracted_text,
    "summary": summary
}

@app.post("/compliance")
async def compliance(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(file_path)

    report = generate_compliance_report(extracted_text)

    return {
        "report": report
    }

from pydantic import BaseModel

class WorkforceRequest(BaseModel):
    question: str


@app.post("/workforce")
async def workforce(request: WorkforceRequest):

    answer = workforce_chat(request.question)

    return {
        "answer": answer
    }
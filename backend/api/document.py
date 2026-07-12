import os

from fastapi import APIRouter

from backend.rag.document_loader import read_pdf

router = APIRouter()

UPLOAD_FOLDER = "backend/uploads"


@router.get("/read-pdf")
def read_document():

    if not os.path.exists(UPLOAD_FOLDER):
        return {
            "error": "Uploads folder not found."
        }

    pdf_files = [
        os.path.join(UPLOAD_FOLDER, file)
        for file in os.listdir(UPLOAD_FOLDER)
        if file.lower().endswith(".pdf")
    ]

    if len(pdf_files) == 0:
        return {
            "error": "No PDF uploaded."
        }

    # Select the latest uploaded PDF
    latest_pdf = max(pdf_files, key=os.path.getmtime)

    text = read_pdf(latest_pdf)

    return {
        "filename": os.path.basename(latest_pdf),
        "characters": len(text),
        "text": text
    }
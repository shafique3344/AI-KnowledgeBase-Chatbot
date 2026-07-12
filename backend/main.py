import os

from fastapi import FastAPI

from backend.services.ollama_service import ask_llm
from backend.rag.document_loader import read_pdf

from backend.api.upload import router as upload_router
from backend.api.document import router as document_router

app = FastAPI(
    title="AI Knowledge Base Chatbot",
    description="AI-powered Knowledge Base Chatbot using FastAPI, LangChain, FAISS, and Ollama",
    version="1.0.0"
)

# Register API routers
app.include_router(upload_router)
app.include_router(document_router)


@app.get("/")
def home():
    return {
        "message": "AI Knowledge Base Chatbot",
        "status": "Running"
    }


@app.get("/ask")
def ask(question: str):

    upload_folder = "backend/uploads"

    if not os.path.exists(upload_folder):
        return {
            "error": "Uploads folder not found."
        }

    pdf_files = [
        os.path.join(upload_folder, file)
        for file in os.listdir(upload_folder)
        if file.lower().endswith(".pdf")
    ]

    if len(pdf_files) == 0:
        return {
            "error": "No PDF uploaded."
        }

    latest_pdf = max(pdf_files, key=os.path.getmtime)

    context = read_pdf(latest_pdf)

    answer = ask_llm(
        question=question,
        context=context
    )

    return {
        "pdf": os.path.basename(latest_pdf),
        "question": question,
        "answer": answer
    }
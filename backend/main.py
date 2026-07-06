from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Base Chatbot API",
    description="Backend API for a Retrieval-Augmented Generation (RAG) chatbot",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Knowledge Base Chatbot"
    }


@app.get("/health")
def health():
    return {
        "status": "Running",
        "server": "FastAPI",
        "version": "1.0.0"
    }


@app.get("/about")
def about():
    return {
        "project": "AI Knowledge Base Chatbot",
        "developer": "Shafique Ahmed",
        "backend": "FastAPI"
    }
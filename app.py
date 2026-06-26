from fastapi import FastAPI
from models.request_models import QuestionRequest

from backend.vector_store import load_vector_store
from backend.retriever import get_retriever
from backend.rag_chain import generate_answer
from fastapi import UploadFile, File
import shutil
import os

from backend.pdf_reader import extract_text
from backend.chunker import create_chunks
from backend.vector_store import build_vector_store, save_vector_store

app = FastAPI(
    title="InsightForge AI",
    version="1.0.0"
)

vector_store = load_vector_store()
retriever = get_retriever(vector_store)

@app.get("/")
def home():
    return {
        "project": "InsightForge AI",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post("/ask")
def ask_question(request: QuestionRequest):

    docs = retriever.invoke(request.question)

    answer = generate_answer(
        request.question,
        docs
    )

    return {
        "question": request.question,
        "answer": answer
    }

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Create uploads folder if it doesn't exist
    os.makedirs("pdfs", exist_ok=True)

    file_path = os.path.join("pdfs", file.filename)

    # Save uploaded PDF
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    text = extract_text(file_path)

    # Create chunks
    chunks = create_chunks(text)

    # Build FAISS index
    vector_store = build_vector_store(chunks)

    # Save FAISS locally
    save_vector_store(vector_store)

    global retriever

    retriever = get_retriever(vector_store)

    return {
        "message": "PDF uploaded successfully!",
        "filename": file.filename,
        "chunks": len(chunks)
    }
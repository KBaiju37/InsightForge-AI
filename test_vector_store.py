from backend.pdf_reader import extract_text
from backend.chunker import create_chunks
from backend.vector_store import (
    build_vector_store,
    save_vector_store
)

text = extract_text("Resume_Data.pdf")

chunks = create_chunks(text)

vector_store = build_vector_store(chunks)

save_vector_store(vector_store)

print("FAISS Index Created Successfully")
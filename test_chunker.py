from backend.pdf_reader import extract_text
from backend.chunker import create_chunks

text = extract_text("Resume_Data.pdf")

chunks = create_chunks(text)

print(f"Total Chunks: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0])
from backend.pdf_reader import extract_text

text = extract_text("Resume_Data.pdf")

print(text[:1000])
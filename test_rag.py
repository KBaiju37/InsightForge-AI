from backend.vector_store import load_vector_store
from backend.retriever import get_retriever
from backend.rag_chain import generate_answer

vector_store = load_vector_store()

retriever = get_retriever(vector_store)

question = input("Ask a question: ")

docs = retriever.invoke(question)

answer = generate_answer(question, docs)

print("\nAnswer:\n")
print(answer)
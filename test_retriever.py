from backend.vector_store import load_vector_store
from backend.retriever import get_retriever

vector_store = load_vector_store()

retriever = get_retriever(vector_store)

query = "What skills does the candidate have?"

docs = retriever.invoke(query)

for i, doc in enumerate(docs, start=1):
    print(f"\n------ Document {i} ------\n")
    print(doc.page_content)
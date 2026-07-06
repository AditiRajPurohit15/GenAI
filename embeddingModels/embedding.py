from dotenv import load_dotenv
from langchain_mistralai import MistralAIEmbeddings

load_dotenv()

embeddings = MistralAIEmbeddings()

texts = [
    "Hello this is Aditi Raj Purohit",
    "Hello your name is idk",
    "I'm loving it"
]

# Embed a single query
query_vector = embeddings.embed_query("Machine Learning")

# Embed a list of documents (pass texts, not the query vector)
doc_vectors = embeddings.embed_documents(texts)

print("query_vector length:", len(query_vector))
print("doc_vectors lengths:", [len(v) for v in doc_vectors])
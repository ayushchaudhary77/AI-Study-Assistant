from embeddings import create_embeddings
from faiss_db import create_faiss_index, search_index

chunks = [
    "CNN is used for image processing",
    "RNN is used for sequential data",
    "Transformers are used in NLP"
]

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

question = "What model is used for images?"

query_embedding = create_embeddings([question])[0]

results = search_index(
    index,
    query_embedding,
    k=2
)

print(results)

for i in results:
    print(chunks[i])
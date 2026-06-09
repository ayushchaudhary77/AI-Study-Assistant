from embeddings import create_embeddings
from faiss_db import create_faiss_index

chunks = [
    "CNN is used for image processing",
    "RNN is used for sequential data",
    "Transformers are used in NLP"
]

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

print("Vectors stored:", index.ntotal)
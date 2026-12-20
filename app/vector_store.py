
import chromadb

from app.chunking import create_chunks
from app.document_loader import load_txt
from app.embeddings import generate_embeddings


# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create or get collection
collection = client.get_or_create_collection(
    name="hr_policy"
)


def store_documents():

    # Load HR document
    content = load_txt("data/hr_policy.txt")

    # Split into chunks
    chunks = create_chunks(content)

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Create unique IDs
    ids = [f"hr_chunk_{i}" for i in range(len(chunks))]

    # Create metadata
    metadatas = [
        {
            "document": "hr_policy.txt",
            "chunk_number": i
        }
        for i in range(len(chunks))
    ]

    # Store in ChromaDB
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print("Documents successfully stored in ChromaDB!")
    print("Total stored chunks:", collection.count())


if __name__ == "__main__":
    store_documents()

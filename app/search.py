
from app.embeddings import model
from app.vector_store import collection


def search_hr_policy(question, top_k=3):

    # Convert user question into an embedding
    query_embedding = model.encode(question).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    print("\nUser Question:", question)
    print("\nRelevant HR Policy Chunks:")

    for index, document in enumerate(results["documents"][0]):
        distance = results["distances"][0][index]
        metadata = results["metadatas"][0][index]

        print(f"\nResult {index + 1}")
        print("Document:", metadata["document"])
        print("Chunk:", metadata["chunk_number"])
        print("Content:", document)
        print("Distance:", distance)


if __name__ == "__main__":

    question = "How many Sick leaves can employees take?"

    search_hr_policy(question)

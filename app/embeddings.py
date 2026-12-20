
from sentence_transformers import SentenceTransformer
from app.chunking import create_chunks
from app.document_loader import load_txt


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    vectors = model.encode(chunks)
    return vectors


if __name__ == "__main__":

    # Load HR document
    content = load_txt("data/hr_policy.txt")

    # Create chunks
    chunks = create_chunks(content)

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    print("Total chunks:", len(chunks))
    print("Total embeddings:", len(embeddings))

    for index, vector in enumerate(embeddings):
        print(f"\nChunk {index + 1}")
        print("Vector dimensions:", len(vector))
        print("First 5 vector values:", vector[:5])
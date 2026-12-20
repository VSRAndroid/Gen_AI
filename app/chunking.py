
def create_chunks(text, chunk_size=300, overlap=50):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk.strip())

        start += chunk_size - overlap

    return [chunk for chunk in chunks if chunk]


if __name__ == "__main__":
    from .document_loader import load_txt

    content = load_txt("data/hr_policy.txt")

    chunks = create_chunks(content)

    print(f"Total chunks created: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):
        print(f"\n--- Chunk {index} ---")
        print(chunk)
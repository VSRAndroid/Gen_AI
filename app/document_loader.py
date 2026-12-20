from pathlib import Path
from pypdf import PdfReader


def load_txt(file_path):
    return Path(file_path).read_text(encoding="utf-8")


def load_pdf(file_path):
    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "content": text
        })

    return pages


if __name__ == "__main__":
    content = load_txt("data/hr_policy.txt")

    print("Document extracted successfully!")
    print(content)

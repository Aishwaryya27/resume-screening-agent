from pathlib import Path

import pymupdf

from docx import Document


def extract_text_from_pdf(file_path: str) -> str:
    text = []

    with pymupdf.open(file_path) as pdf:
        for page in pdf:
            page_text = page.get_text()
            if page_text:
                text.append(page_text)

    return "\n".join(text).strip()


def extract_text_from_docx(file_path: str) -> str:
    document = Document(file_path)

    paragraphs = [
        paragraph.text.strip()
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)


def extract_resume_text(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    if extension == ".docx":
        return extract_text_from_docx(file_path)

    if extension == ".txt":
        return path.read_text(encoding="utf-8")

    raise ValueError(
        f"Unsupported file format: {extension}. "
        "Supported formats: PDF, DOCX, TXT."
    )

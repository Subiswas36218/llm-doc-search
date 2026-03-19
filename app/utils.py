import os
from typing import List
from pypdf import PdfReader


# ---------------------------
# TEXT PROCESSING
# ---------------------------

def clean_text(text: str) -> str:
    if not text:
        return ""
    return " ".join(text.strip().split())


def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


# ---------------------------
# FILE HANDLING
# ---------------------------

def allowed_file(filename: str) -> bool:
    allowed_extensions = {"pdf", "txt", "docx"}
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions


def extract_text_from_pdf(file) -> str:
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()

    return text


# ---------------------------
# DOCUMENT PREPARATION
# ---------------------------

def prepare_documents(texts: List[str]) -> List[str]:
    processed = []

    for text in texts:
        cleaned = clean_text(text)
        chunks = split_text(cleaned)
        processed.extend(chunks)

    return processed
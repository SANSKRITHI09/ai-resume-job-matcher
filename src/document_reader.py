from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from docx import Document

def read_uploaded_file(uploaded_file) -> str:
    suffix = Path(uploaded_file.name).suffix.lower()
    content = uploaded_file.getvalue()
    if suffix == ".txt":
        return content.decode("utf-8", errors="replace")
    if suffix == ".pdf":
        return "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(content)).pages)
    if suffix == ".docx":
        return "\n".join(p.text for p in Document(BytesIO(content)).paragraphs)
    raise ValueError("Supported formats: TXT, PDF and DOCX.")

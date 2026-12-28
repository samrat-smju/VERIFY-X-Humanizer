from io import BytesIO
from pathlib import Path
from docx import Document
from pypdf import PdfReader
from pptx import Presentation

ALLOWED = {".txt", ".docx", ".pdf", ".pptx"}

def extract_text(filename: str, data: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED:
        raise ValueError("Supported formats: TXT, DOCX, PDF, PPTX.")
    if suffix == ".txt":
        return data.decode("utf-8-sig", errors="replace")
    if suffix == ".docx":
        doc = Document(BytesIO(data))
        output = [p.text for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                output.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(output)
    if suffix == ".pdf":
        reader = PdfReader(BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    deck = Presentation(BytesIO(data))
    slides = []
    for number, slide in enumerate(deck.slides, 1):
        texts = [shape.text for shape in slide.shapes
                 if getattr(shape, "has_text_frame", False) and shape.text.strip()]
        if texts:
            slides.append(f"[Slide {number}]\n" + "\n".join(texts))
    return "\n\n".join(slides)

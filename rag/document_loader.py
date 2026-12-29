from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path):
    """
    Extract text from a PDF document.
    """

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def load_txt(file_path):
    """
    Read text from a TXT document.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def load_document(file_path):
    """
    Load PDF or TXT documents.
    """

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(
            "Unsupported file format. Upload PDF or TXT."
        )
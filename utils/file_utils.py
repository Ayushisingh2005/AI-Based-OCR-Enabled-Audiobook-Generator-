"""
file_utils.py
---------------------------------------------
Handles:
- Extracting text from PDF files
- Extracting text from DOCX files
- Extracting text from TXT files
- Extracting text from IMAGE files using OCR
- Saving uploaded files safely
---------------------------------------------
"""

import fitz                    # PDF processing (PyMuPDF)
import docx                    # DOCX processing
import os
import cv2                     # Image processing
import pytesseract             # OCR engine

# -------------------------------------------------
# NOTE (Windows users only):
# Uncomment and set this path if Tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# -------------------------------------------------


# -------------------------------------------------
# PDF TEXT EXTRACTION
# -------------------------------------------------
def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


# -------------------------------------------------
# DOCX TEXT EXTRACTION
# -------------------------------------------------
def extract_text_from_docx(docx_path):
    doc = docx.Document(docx_path)
    return "\n".join([p.text for p in doc.paragraphs])


# -------------------------------------------------
# TXT TEXT EXTRACTION
# -------------------------------------------------
def extract_text_from_txt(txt_path):
    with open(txt_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# -------------------------------------------------
# IMAGE OCR TEXT EXTRACTION
# -------------------------------------------------
def extract_text_from_image(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

    text = pytesseract.image_to_string(gray)
    return text.strip()


# -------------------------------------------------
# UNIVERSAL FILE TEXT EXTRACTION
# -------------------------------------------------
def extract_text_from_file(path):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(path)
    if ext == ".docx":
        return extract_text_from_docx(path)
    if ext == ".txt":
        return extract_text_from_txt(path)
    if ext in [".jpg", ".jpeg", ".png"]:
        return extract_text_from_image(path)

    raise ValueError("Unsupported file format.")


# -------------------------------------------------
# SAVE UPLOADED FILE
# -------------------------------------------------
def save_uploaded_file(uploaded_file, folder="uploads"):
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path

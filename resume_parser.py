import os
import logging
from PyPDF2 import PdfReader
import docx

logging.basicConfig(filename="logs/app.log", level=logging.INFO)

class ResumeParser:
    def extract_text_from_pdf(self, file):
        try:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            logging.error(f"PDF Extraction Error: {e}")
            return ""

    def extract_text_from_docx(self, file):
        try:
            doc = docx.Document(file)
            return "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            logging.error(f"DOCX Extraction Error: {e}")
            return ""

    def extract_text(self, file):
        if file.name.endswith(".pdf"):
            return self.extract_text_from_pdf(file)
        elif file.name.endswith(".docx"):
            return self.extract_text_from_docx(file)
        else:
            return ""

from pathlib import Path
from pypdf import PdfReader
from core.config import Config


class PDFLoader:

    # Handles loading and extracting text from PDF documents.
    def __init__(self, pdf_path):
        self.pdf_path = Path(pdf_path)
        self.reader = None

    def open_pdf(self):
        
        # Opens the PDF and creates a PdfReader object.
    
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {self.pdf_path}")

        self.reader = PdfReader(self.pdf_path)

        return len(self.reader.pages)

    def extract_text(self):
        
        #Extracts text from every page of the PDF.
        
        documents = []

        for page_number, page in enumerate(self.reader.pages, start=1):
            text = page.extract_text()

            if text:
                documents.append(
                    {
                        "page": page_number,
                        "content": text
                    }
                )

        return documents

    def load(self):
        
        # Complete PDF loading workflow.
        
        self.open_pdf()
        return self.extract_text()
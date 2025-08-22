import pytesseract
from pdf2image import convert_from_path


class PDFProcessor:
    def __init__(self, pdf_path, poppler_path, tesseract_path):
        self.pdf_path = pdf_path
        self.poppler_path = poppler_path
        self.tesseract_path = tesseract_path
        pytesseract.pytesseract.tesseract_cmd = self.tesseract_path

    def convert_pdf_to_images(self):
        """Converte o PDF em imagens usando o poppler."""
        return convert_from_path(self.pdf_path, poppler_path=self.poppler_path)

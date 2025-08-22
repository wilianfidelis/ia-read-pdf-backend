import pytesseract


class OCRProcessor:
    def __init__(self, lang="por"):
        self.lang = lang

    def process_images(self, images):
        """Processa uma lista de imagens."""
        texto = ""
        for index, image in enumerate(images, start=1):
            print(f"PROCESSANDO PÁGINA {index}")
            texto_pagina = pytesseract.image_to_string(image, lang=self.lang, config='preserve_interword_spaces')
            texto += texto_pagina
        return texto

    def process_image(self, image, pagina):
        """Processa uma única imagem."""
        yield f"PROCESSANDO PÁGINA {pagina}\n"
        return pytesseract.image_to_string(image, lang=self.lang)

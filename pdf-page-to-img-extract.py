# Script para convertir cada pagina en imagen

import fitz
import os

pdf_path = "book.pdf"
output_folder = "folder"

os.makedirs(output_folder, exist_ok=True)

doc = fitz.open(pdf_path)

for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(dpi=200)
    output_path = os.path.join(output_folder, f"img_{i}.png")
    pix.save(output_path)

print("¡Todas las páginas se guardaron como PNG!")

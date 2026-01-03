# Script para extraer todas las imagenes de un pdf

import fitz
import os

pdf_path = "book.pdf"
output_folder = "folder"

os.makedirs(output_folder, exist_ok=True)
pdf = fitz.open(pdf_path)

count = 0
for page_number in range(len(pdf)):
    for img_index, img in enumerate(pdf.get_page_images(page_number)):
        xref = img[0]
        base_image = pdf.extract_image(xref)
        image_bytes = base_image["image"]
        image_ext = base_image["ext"]
        image_filename = f"{output_folder}/img_{(page_number)+1}.png"

        with open(image_filename, "wb") as f:
            f.write(image_bytes)
        count += 1

print(f"✅ {count} imágenes extraídas en la carpeta: {output_folder}")

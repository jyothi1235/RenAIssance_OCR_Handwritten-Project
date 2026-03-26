from pdf2image import convert_from_path
import os

def pdf_to_images(pdf_path, output_folder, poppler_path, dpi=150):
    os.makedirs(output_folder, exist_ok=True)
    pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]

    images = convert_from_path(pdf_path, poppler_path=poppler_path, dpi=dpi)

    saved_paths = []
    for i, img in enumerate(images):
        save_path = os.path.join(output_folder, f"{pdf_name}_page_{i+1}.png")
        img.save(save_path, "PNG")
        saved_paths.append(save_path)

    return saved_paths
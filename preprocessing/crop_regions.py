from PIL import Image
import os

def make_crops(image_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    img = Image.open(image_path)

    boxes = [
        (150, 150, 1500, 500),
        (150, 500, 1500, 900),
        (150, 900, 1500, 1300),
    ]

    saved_paths = []
    for idx, box in enumerate(boxes, start=1):
        crop = img.crop(box)
        save_path = os.path.join(output_dir, f"crop_{idx}.png")
        crop.save(save_path)
        saved_paths.append(save_path)

    return saved_paths
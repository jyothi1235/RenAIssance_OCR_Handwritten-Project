from PIL import Image
import torch
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

def load_model(model_id="microsoft/trocr-base-handwritten"):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    processor = TrOCRProcessor.from_pretrained(model_id)
    model = VisionEncoderDecoderModel.from_pretrained(model_id).to(device)
    return processor, model, device

def run_ocr(image_path, processor, model, device, max_new_tokens=128):
    image = Image.open(image_path).convert("RGB")
    pixel_values = processor(images=image, return_tensors="pt").pixel_values.to(device)
    generated_ids = model.generate(pixel_values, max_new_tokens=max_new_tokens)
    text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
    return text
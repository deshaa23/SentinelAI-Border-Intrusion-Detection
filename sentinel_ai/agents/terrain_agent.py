from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import io
import torch

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)


def run_terrain_agent(image_bytes):

    image = Image.open(
        io.BytesIO(image_bytes)
    ).convert("RGB")

    inputs = processor(
        image,
        return_tensors="pt"
    )

    out = model.generate(
        **inputs,
        max_new_tokens=30
    )

    caption = processor.decode(
        out[0],
        skip_special_tokens=True
    )

    return {
        "caption": caption
    }
from ultralytics import YOLO
from sahi import AutoDetectionModel
from sahi.predict import get_sliced_prediction

from PIL import Image
import io
import numpy as np

MODEL_PATH = r"runs/detect/SentinelAI/border_intrusion/weights/best.pt"

yolo_model = YOLO(MODEL_PATH)

detection_model = AutoDetectionModel.from_pretrained(
    model_type="yolov8",
    model_path=MODEL_PATH,
    confidence_threshold=0.25,
    device="cpu"
)

def detect(image_bytes):

    image = Image.open(
        io.BytesIO(image_bytes)
    ).convert("RGB")

    image_np = np.array(image)

    result = get_sliced_prediction(
        image_np,
        detection_model,
        slice_height=320,
        slice_width=320,
        overlap_height_ratio=0.2,
        overlap_width_ratio=0.2
    )

    detections = []

    for pred in result.object_prediction_list:

        detections.append({
            "label": pred.category.name,
            "confidence": round(
                pred.score.value,
                3
            ),
            "bbox": [
                pred.bbox.minx,
                pred.bbox.miny,
                pred.bbox.maxx,
                pred.bbox.maxy
            ]
        })

    yolo_results = yolo_model.predict(
        image,
        verbose=False
    )

    overlay = yolo_results[0].plot()

    return detections, overlay
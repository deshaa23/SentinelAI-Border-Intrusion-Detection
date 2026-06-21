from ultralytics import YOLO

model = YOLO(
    "SentinelAI/border_intrusion/weights/best.pt"
)

results = model.predict(
    source="dataset/test/images",
    save=True,
    conf=0.25
)

print("Inference Complete!")
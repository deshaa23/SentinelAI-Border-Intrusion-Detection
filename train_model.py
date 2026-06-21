from ultralytics import YOLO

def main():

    # Load pretrained YOLOv8n
    model = YOLO("yolov8n.pt")

    # Train
    results = model.train(
        data="dataset/data.yaml",
        epochs=10,
        imgsz=640,
        batch=2,
        device="cpu",
        project="SentinelAI",
        name="border_intrusion",
        exist_ok=True
    )

    print("Training Completed!")

if __name__ == "__main__":
    main()
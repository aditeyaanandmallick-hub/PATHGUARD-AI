
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError
from ultralytics import YOLO


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "outputs"
MODEL_NAME = "yolov8n.pt"
CONFIDENCE_THRESHOLD = 0.35

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

_model = None


def load_model():
    global _model

    if _model is None:
        _model = YOLO(MODEL_NAME)

    return _model


def analyze_image(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError("The uploaded image does not exist.")

    try:
        with Image.open(image_path) as source:
            source = ImageOps.exif_transpose(source)
            rgb_image = np.array(source.convert("RGB"))

    except (UnidentifiedImageError, OSError, ValueError):
        raise ValueError(
            "The uploaded file is not a valid or readable image."
        )

    image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

    model = load_model()

    results = model.predict(
        source=image,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False
    )

    detections = []

    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            coordinates = box.xyxy[0].tolist()

            detections.append({
                "label": model.names[class_id],
                "confidence": round(confidence, 3),
                "box": [round(value) for value in coordinates]
            })

    annotated_image = results[0].plot()
    output_path = OUTPUT_DIR / f"{image_path.stem}_analysed.jpg"

    if not cv2.imwrite(str(output_path), annotated_image):
        raise RuntimeError("Could not save the analysed image.")

    height, width = image.shape[:2]

    return {
        "filename": image_path.name,
        "width": width,
        "height": height,
        "detections": detections,
        "output_path": str(output_path)
    }

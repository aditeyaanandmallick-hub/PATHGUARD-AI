
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError
from ultralytics import YOLO


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "outputs"

VEHICLE_MODEL_PATH = (
    BASE_DIR / "models" / "UVH-26-MV-YOLOv11-S.pt"
)

PERSON_MODEL_NAME = "yolov8n.pt"

VEHICLE_CONFIDENCE = 0.50
PERSON_CONFIDENCE = 0.35

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

_vehicle_model = None
_person_model = None


def load_models():
    global _vehicle_model, _person_model

    if _vehicle_model is None:
        if not VEHICLE_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Vehicle model not found: {VEHICLE_MODEL_PATH}"
            )

        _vehicle_model = YOLO(str(VEHICLE_MODEL_PATH))

    if _person_model is None:
        _person_model = YOLO(PERSON_MODEL_NAME)

    return _vehicle_model, _person_model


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

    vehicle_model, person_model = load_models()

    vehicle_results = vehicle_model.predict(
        source=image,
        conf=VEHICLE_CONFIDENCE,
        verbose=False
    )

    person_results = person_model.predict(
        source=image,
        conf=PERSON_CONFIDENCE,
        classes=[0],
        verbose=False
    )

    detections = []
    annotated_image = vehicle_results[0].plot()

    for result in vehicle_results:
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            coordinates = box.xyxy[0].tolist()

            detections.append({
                "label": vehicle_model.names[class_id],
                "confidence": round(confidence, 3),
                "box": [round(value) for value in coordinates]
            })

    for result in person_results:
        for box in result.boxes:
            confidence = float(box.conf[0].item())
            coordinates = [
                round(value)
                for value in box.xyxy[0].tolist()
            ]

            x1, y1, x2, y2 = coordinates

            cv2.rectangle(
                annotated_image,
                (x1, y1),
                (x2, y2),
                (255, 180, 0),
                2
            )

            cv2.putText(
                annotated_image,
                f"Person {confidence:.2f}",
                (x1, max(y1 - 8, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (255, 180, 0),
                2
            )

            detections.append({
                "label": "Person",
                "confidence": round(confidence, 3),
                "box": coordinates
            })

    output_path = (
        OUTPUT_DIR / f"{image_path.stem}_analysed.jpg"
    )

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

# core/inference_engine.py

from ultralytics import YOLO
from domain.detection import Detection


class InferenceEngine:
    def __init__(self, model_path: str, confidence_threshold: float = 0.25, iou_threshold: float = 0.45):
        self.model = YOLO(model_path)
        self.confidence_threshold = confidence_threshold
        self.iou_threshold = iou_threshold
        self.class_map = self.model.names

    def infer_frame(self, frame):
        results = self.model.predict(
            source=frame,
            conf=self.confidence_threshold,
            iou=self.iou_threshold,
            verbose=False
        )

        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls.item())
                label = self.class_map[class_id]
                confidence = float(box.conf.item())
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                detections.append(
                    Detection(
                        state=label,
                        confidence=confidence,
                        bbox=(x1, y1, x2, y2)
                    )
                )

        return detections
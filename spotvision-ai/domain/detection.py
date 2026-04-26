# domain/detection.py

class Detection:
    def __init__(self, state: str, confidence: float, bbox: tuple):
        self.state = state
        self.confidence = confidence
        self.bbox = bbox  # (x1, y1, x2, y2)

    def to_dict(self):
        return {
            "state": self.state,
            "confidence": round(self.confidence, 3),
            "bbox": {
                "x1": self.bbox[0],
                "y1": self.bbox[1],
                "x2": self.bbox[2],
                "y2": self.bbox[3],
            }
        }
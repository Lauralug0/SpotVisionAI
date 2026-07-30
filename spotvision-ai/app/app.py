import sys
import tempfile
import os
from pathlib import Path

# Make `spotvision-ai/` importable regardless of the working directory
# this script is launched from (fixes `ModuleNotFoundError: core`/`domain`).
SERVICE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SERVICE_ROOT))

from flask import Flask, request, jsonify

from core.inference_engine import InferenceEngine
from core.video_processor import VideoProcessor

app = Flask(__name__)

MODEL_PATH = str(SERVICE_ROOT / "models" / "best.pt")
engine = InferenceEngine(model_path=MODEL_PATH)


def _is_occupied(state: str) -> bool:
    return "occupied" in state.lower()


def _is_free(state: str) -> bool:
    normalized = state.lower()
    return "free" in normalized or "empty" in normalized


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "SpotVision AI"
    })


@app.route("/infer", methods=["POST"])
def infer():
    if "video" not in request.files:
        return jsonify({"error": "Video file is required"}), 400

    video_file = request.files["video"]
    suffix = Path(video_file.filename or "").suffix or ".mp4"

    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp:
        video_path = temp.name
        video_file.save(video_path)

    try:
        processor = VideoProcessor(video_path)

        total_free = 0
        total_occupied = 0
        frames_processed = 0

        for _, frame in processor.frames():
            detections = engine.infer_frame(frame)

            for det in detections:
                if _is_occupied(det.state):
                    total_occupied += 1
                elif _is_free(det.state):
                    total_free += 1

            frames_processed += 1
    finally:
        os.remove(video_path)

    return jsonify({
        "frames_processed": frames_processed,
        "summary": {
            "free": total_free,
            "occupied": total_occupied
        }
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, request, jsonify
import tempfile
import os

from core.inference_engine import InferenceEngine
from core.video_processor import VideoProcessor

app = Flask(__name__)

MODEL_PATH = "models/best.pt"
engine = InferenceEngine(model_path=MODEL_PATH)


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

    with tempfile.NamedTemporaryFile(delete=False) as temp:
        video_path = temp.name
        video_file.save(video_path)

    processor = VideoProcessor(video_path)

    total_free = 0
    total_occupied = 0
    frames_processed = 0

    for _, frame in processor.frames():
        detections = engine.infer_frame(frame)

        for det in detections:
            if det.state == "space_free":
                total_free += 1
            elif det.state == "space_occupied":
                total_occupied += 1

        frames_processed += 1

    os.remove(video_path)

    return jsonify({
        "frames_processed": frames_processed,
        "summary": {
            "free": total_free,
            "occupied": total_occupied
        }
    })
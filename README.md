# SpotVision AI

Automatic Parking Slot Occupancy Detection using Computer Vision

## Project Description

SpotVision AI is a computer vision system designed to automatically detect
parking slot occupancy from video streams. The project is implemented as an
inference service that exposes its results exclusively through an API.

The system uses a multiclass object detection model that directly identifies
parking slots as empty or occupied. This approach eliminates the need for
manual slot mapping, external geometric rules, or additional reasoning layers
outside the model.

## Project Objective

Design and implement an inference service capable of automatically detecting
empty and occupied parking slots from video input, exposing results through a
clearly defined API, validating system behavior with Postman, and ensuring
portability through containerized execution.

## Problem Formulation

Parking slot occupancy detection is formulated as a multiclass object
detection problem. Instead of detecting vehicles and inferring occupancy
through post-inference logic, the model is trained to directly classify each
parking slot as either empty or occupied.

## Technical Approach

SpotVision AI is built around a YOLOv8 object detection model trained on
parking imagery. During inference, the model processes each video frame and
produces bounding boxes for parking slots along with their predicted
occupancy class.

## System Architecture

```
Video input
  -> Multiclass object detection model (YOLOv8)
  -> Automatic parking slot classification
  -> Structured inference output
  -> Exposure through an API
  -> Validation using Postman
```

The system does not provide a browser-based interface or graphical UI.

## API

### Health Check

`GET /health`

```json
{ "status": "ok", "service": "SpotVision AI" }
```

### Inference

`POST /infer`

**Input:** video file provided as form data under the `video` field.

**Response:**

```json
{
  "frames_processed": 120,
  "summary": {
    "free": 9,
    "occupied": 15
  }
}
```

## Project Structure

```
SpotVisionAI/
├── .gitignore
├── .env.example
├── README.md
├── Dockerfile
├── requirements.txt
├── spotvision-ai/            # deployable inference service
│   ├── app/
│   │   └── app.py
│   ├── core/
│   │   ├── inference_engine.py
│   │   └── video_processor.py
│   ├── domain/
│   │   └── detection.py
│   └── models/
│       └── best.pt
├── notebooks/                # training and experimentation notebooks
│   ├── SpotVisionAI_Training.ipynb
│   ├── SpotVisionAI_Finetuning.ipynb
│   └── SpotVisionAI_Inference.ipynb
└── dataset/                  # local only, not committed
    ├── train/
    ├── valid/
    └── test/
```

Only the files required to understand, reproduce, and deploy the system are
included in the GitHub repository. Datasets, generated artifacts, and raw
video files are intentionally excluded.

## How to Run

### Locally

```bash
git clone https://github.com/Lauralug0/SpotVisionAI.git
cd SpotVisionAI
pip install -r requirements.txt
python spotvision-ai/app/app.py
```

The API is now available at `http://localhost:5000`.

### With Docker

```bash
docker build -t spotvision-ai .
docker run -p 5000:5000 spotvision-ai
```

### Testing the API

Use Postman (or `curl`) to call the endpoints:

```bash
curl http://localhost:5000/health
curl -X POST -F "video=@/path/to/video.mp4" http://localhost:5000/infer
```

## Fine-tuning

`notebooks/SpotVisionAI_Finetuning.ipynb` pulls its training dataset from
Roboflow and requires a `ROBOFLOW_API_KEY`. Copy `.env.example` to `.env` and
set your own key there — never hardcode it in the notebook.

## Tech Stack

Python, YOLOv8, OpenCV, Flask, Docker

## Results

The system performs automatic parking slot occupancy detection and returns
structured inference results through the API, with stable multiclass
detection behavior across test video sequences.

## Academic Context

This project is developed as part of a graduate-level course in data science
systems (Full Stack Data Science Systems). Technical decisions prioritize
system robustness, architectural clarity, and deployment feasibility.

## Reproducibility

Only the `spotvision-ai/` directory plus `Dockerfile` and `requirements.txt`
are required to deploy the service. Jupyter notebooks are provided for
experimentation and model development. Large datasets and generated
artifacts are excluded from version control.

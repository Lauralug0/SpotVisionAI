**SpotVision AI**  
Automatic Parking Slot Occupancy Detection using Computer Vision

\---

**Project Description**

SpotVision AI is a computer vision system designed to automatically detect parking slot occupancy from images or video streams. The project is implemented as an inference service that exposes its results exclusively through an application programming interface.

The system uses a multiclase object detection model that directly identifies parking slots as empty or occupied. This approach eliminates the need for manual slot mapping, external geometric rules, or additional reasoning layers outside the model.

The project follows a data science systems engineering approach with emphasis on automation, reproducibility, architectural clarity, and readiness for deployment in production environments.

\---

**Project Objective**

The main objective of SpotVision AI is to design and implement a professional inference service capable of automatically detecting empty and occupied parking slots, processing image or video inputs without manual intervention, exposing results through a clearly defined application programming interface, validating system behavior using Postman, and ensuring system portability through containerized execution.

\---

**Problem Formulation**

Parking slot occupancy detection is formulated as a multiclase object detection problem. Instead of detecting vehicles and inferring occupancy through post inference logic, the model is trained to directly classify each parking slot as either empty or occupied.

This formulation simplifies the inference pipeline and enables a fully automated system in which occupancy is derived directly from visual information.

\---

**Technical Approach**

SpotVision AI is built around a deep learning object detection model trained on parking imagery. During inference, the model processes each input image or video frame and produces bounding boxes corresponding to parking slots along with their predicted occupancy class.

By learning slot occupancy directly during training, the system avoids manual calibration and reduces dependency on environment specific configuration. This design supports scalability and aligns with modern machine learning deployment practices.

\---

**System Architecture**

The conceptual pipeline of SpotVision AI is defined as follows:

Image or video input  
Multiclase object detection model  
Automatic parking slot classification  
Structured inference output  
Exposure through an application programming interface  
Validation using Postman

The system does not provide any browser based interface or graphical user interaction.

\---

**Application Programming Interface**

SpotVision AI exposes a minimal and focused application programming interface designed for integration with external systems.

\---

**Health Check Endpoint**

Method  
GET

Route  
health

Expected response  
{ "status": "ok" }

\---

**Inference Endpoint**

Method  
POST

Route  
infer

Input  
Image or video file provided as form data

Response  
The response contains a structured summary of the detected parking slots and their occupancy state. An example response is shown below.

{
"slots\_detected": 24,
"occupied": 15,
"empty": 9,
"class\_distribution": {
"space occupied": 15,
"space empty": 9
}
}

\---

**Project Structure**

The project is organized following a modular structure that supports separation of responsibilities and straightforward containerization.



Local Development Structure



SpotVisionAI/

├── dataset/                 # Training, validation and test splits

├── spotvision-ai/            # Deployable inference service

├── notebooks/               # Training and experimentation notebooks

├── artifacts/               # Generated training artifacts (local only)

├── datasets/                # Temporary datasets for fine-tuning (local only)

└── video/                   # Source video data (local only)



GitHub Repository Structure



SpotVisionAI/

├── .gitignore

├── README.md

├── Dockerfile

├── requirements.txt

│

├── spotvision-ai/

│   ├── app/

│   ├── core/

│   ├── domain/

│   └── models/

│       └── best.pt

│

├── notebooks/

│   ├── SpotVisionAI\_Training.ipynb

│   ├── SpotVisionAI\_Finetuning.ipynb

│   └── SpotVisionAI\_Inference.ipynb

│

└── dataset/

&#x20;   ├── train/

&#x20;   ├── valid/

&#x20;   └── test/



Only the files required to understand, reproduce, and deploy the system are included in the GitHub repository. Large datasets, generated artifacts, and raw video files are intentionally excluded in accordance with machine learning system best practices.



\---

**How to Run**

The project is designed to be executed as an inference service and consumed through an external client.

After installation and execution, the application programming interface is available for interaction using Postman or similar tools. All inference requests and validations must be performed through the API, not through a web browser.

\---

**Tech Stack**

Python  
YOLOv8  
OpenCV  
Flask  
Docker

\---

**Results**

The system successfully performs automatic parking slot occupancy detection and returns structured inference results through the application programming interface.

The current implementation demonstrates stable multiclase detection behavior, consistent slot classification, and reliable inference responses suitable for integration into larger systems.

\---

**Academic Context**

This project is developed as part of a graduate level course in data science systems. All technical decisions are grounded in engineering principles, prioritizing system robustness, architectural clarity, and deployment feasibility rather than experimental optimization.

\---

**Conclusion**

SpotVision AI demonstrates how parking slot occupancy detection can be implemented as a fully automated computer vision service. By framing the problem as a multiclase object detection task and exposing inference results through an application programming interface, the system aligns with real world machine learning engineering practices and supports scalable and reproducible deployment.

\---

\*\* Reproducibility\*\*

Only the `spotvision-ai/` directory is required to deploy the system.
Jupyter notebooks are provided for experimentation and model development.
Large datasets and generated artifacts are excluded from version control.


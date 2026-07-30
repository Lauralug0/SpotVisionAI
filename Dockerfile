FROM python:3.9-slim

ENV DEBIAN_FRONTEND=noninteractive

# System dependencies needed by OpenCV and YOLO
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set application root
WORKDIR /app

# Install Python dependencies first so this layer is cached independently
# of application code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy only the deployable service (notebooks, dataset, artifacts are
# intentionally excluded from the image)
COPY spotvision-ai/ ./spotvision-ai/

# Expose Flask port
EXPOSE 5000

# Run the application
CMD ["python", "spotvision-ai/app/app.py"]

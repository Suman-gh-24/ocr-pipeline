FROM python:3.11-slim

WORKDIR /app

# Install Tesseract and other dependencies
RUN apt-get update && apt-get install -y tesseract-ocr libgl1-mesa-glx

# Copy and install Python requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download spaCy model
RUN python -m spacy download en_core_web_sm

# Copy the application code
COPY . .

# Expose the API port
EXPOSE 8000

# Command to run the application
CMD ["python", "main.py"]

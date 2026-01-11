# Optical Character Recognition (OCR) Pipeline

A production-grade end-to-end OCR pipeline built with Python, OpenCV, Tesseract, and FastAPI.

## Features
- **Pre-processing**: Grayscale conversion, noise removal, and Otsu's thresholding using OpenCV.
- **OCR Engine**: Tesseract OCR integration via `pytesseract`.
- **Post-processing**: NLP-based text cleaning and correction using `spaCy`.
- **Interfaces**: Both CLI and REST API (FastAPI) support.
- **Containerization**: Fully Dockerized for easy deployment.

## Project Structure
```text
ocr_pipeline/
├── src/
│   ├── __init__.py
│   ├── preprocessor.py  # OpenCV image processing
│   ├── ocr_engine.py    # Tesseract integration
│   ├── postprocessor.py # NLP text correction
│   └── utils.py         # File handling utilities
├── data/
│   ├── input/           # Place input images here
│   └── output/          # OCR results will be saved here
├── main.py              # Entry point (CLI/API)
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
└── README.md            # Documentation
```

## Setup Instructions

### Local Setup
1. **Install Tesseract OCR**:
   - Ubuntu: `sudo apt-get install tesseract-ocr`
   - macOS: `brew install tesseract`
   - Windows: Download installer from [Tesseract at UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).

2. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

### Docker Setup
1. **Build the Image**:
   ```bash
   docker build -t ocr-pipeline .
   ```

2. **Run the Container**:
   ```bash
   docker run -p 8000:8000 ocr-pipeline python main.py --api
   ```

## Usage

### CLI Mode
Process a single image:
```bash
python main.py --input data/input/sample1.png
```

Process a folder of images:
```bash
python main.py --input data/input/
```

### API Mode
Start the API server:
```bash
python main.py --api
```
The API will be available at `http://localhost:8000`. You can access the interactive documentation at `http://localhost:8000/docs`.

**Example API Request (using curl):**
```bash
curl -X 'POST' \
  'http://localhost:8000/ocr/' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@data/input/sample1.png;type=image/png'
```

## Testing
Run the pipeline on sample data:
```bash
python main.py --input data/input/
```
Check `data/output/` for the results.

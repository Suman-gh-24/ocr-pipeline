import argparse
import os
import uvicorn
from fastapi import FastAPI, UploadFile, File, HTTPException
from src.preprocessor import ImagePreprocessor
from src.ocr_engine import OCREngine
from src.postprocessor import PostProcessor
from src.utils import get_image_files, save_text
import shutil

app = FastAPI(title="OCR Pipeline API")

class OCRPipeline:
    def __init__(self):
        self.preprocessor = ImagePreprocessor()
        self.ocr_engine = OCREngine()
        self.postprocessor = PostProcessor()

    def run_on_image(self, image_path):
        """Run the full pipeline on a single image."""
        try:
            # 1. Pre-processing
            processed_img = self.preprocessor.process(image_path)
            
            # 2. OCR
            raw_text = self.ocr_engine.extract_text(processed_img)
            
            # 3. Post-processing
            final_text = self.postprocessor.process(raw_text)
            return final_text
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return None

pipeline = OCRPipeline()

@app.post("/ocr/")
async def ocr_endpoint(file: UploadFile = File(...)):
    """API endpoint for OCR."""
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    result = pipeline.run_on_image(temp_path)
    os.remove(temp_path)
    
    if result is None:
        raise HTTPException(status_code=500, detail="OCR processing failed")
    
    return {"filename": file.filename, "text": result}

def run_cli():
    parser = argparse.ArgumentParser(description="OCR Pipeline CLI")
    parser.add_argument("--input", required=False, help="Path to image file or folder")
    parser.add_argument("--output", default="data/output", help="Path to save output text files")
    parser.add_argument("--api", action="store_true", help="Run as REST API")
    
    args = parser.parse_args()
    
    if args.api:
        uvicorn.run(app, host="0.0.0.0", port=8000)
        return

    if not args.input:
        parser.print_help()
        return

    input_files = get_image_files(args.input)
    if not input_files:
        print(f"No valid image files found at {args.input}")
        return

    print(f"Processing {len(input_files)} files...")
    
    for img_path in input_files:
        print(f"Processing: {img_path}")
        text = pipeline.run_on_image(img_path)
        
        if text:
            filename = os.path.basename(img_path)
            output_filename = os.path.splitext(filename)[0] + ".txt"
            output_path = os.path.join(args.output, output_filename)
            save_text(text, output_path)
            print(f"Result saved to {output_path}")
            print("-" * 20)
            print(text)
            print("-" * 20)

if __name__ == "__main__":
    run_cli()

import pytesseract
from PIL import Image
import numpy as np

class OCREngine:
    """
    Wrapper for Tesseract OCR using pytesseract.
    """
    
    def __init__(self, tesseract_cmd=None):
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    def extract_text(self, image):
        """
        Extract text from an image (numpy array or PIL Image).
        """
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
            
        # config='--psm 3' (Fully automatic page segmentation, but no OSD)
        text = pytesseract.image_to_string(image, config='--psm 3')
        return text.strip()

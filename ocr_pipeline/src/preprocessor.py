import cv2
import numpy as np

class ImagePreprocessor:
    """
    Handles image preprocessing tasks to improve OCR accuracy using OpenCV.
    """
    
    @staticmethod
    def to_grayscale(image):
        """Convert image to grayscale."""
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    @staticmethod
    def remove_noise(image):
        """Apply Gaussian blur to remove noise."""
        return cv2.GaussianBlur(image, (5, 5), 0)

    @staticmethod
    def thresholding(image):
        """Apply Otsu's thresholding for binarization."""
        return cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

    @staticmethod
    def dilate(image):
        """Apply dilation to make text bolder."""
        kernel = np.ones((5, 5), np.uint8)
        return cv2.dilate(image, kernel, iterations=1)

    @staticmethod
    def erode(image):
        """Apply erosion to make text thinner."""
        kernel = np.ones((5, 5), np.uint8)
        return cv2.erode(image, kernel, iterations=1)

    @staticmethod
    def opening(image):
        """Apply morphological opening (erosion followed by dilation)."""
        kernel = np.ones((5, 5), np.uint8)
        return cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)

    def process(self, image_path):
        """
        Execute the full preprocessing pipeline.
        """
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not read image at {image_path}")
            
        gray = self.to_grayscale(image)
        # Simple thresholding often works best for clean text
        thresh = self.thresholding(gray)
        return thresh

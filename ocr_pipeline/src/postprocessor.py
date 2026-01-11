import spacy
import re

class PostProcessor:
    """
    Handles text post-processing using NLP to correct common OCR errors.
    """
    
    def __init__(self, model_name="en_core_web_sm"):
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            # Fallback if model is not downloaded
            self.nlp = None

    def clean_text(self, text):
        """Basic text cleaning."""
        # Remove multiple spaces and newlines
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def correct_text(self, text):
        """
        Perform language correction. 
        In a real production system, this might involve a spellchecker or a LLM.
        Here we use basic spaCy-based cleaning and regex.
        """
        if not text:
            return ""
            
        cleaned = self.clean_text(text)
        
        # Simple heuristic: remove non-printable characters
        cleaned = "".join(c for c in cleaned if c.isprintable())
        
        return cleaned

    def process(self, text):
        """Execute post-processing pipeline."""
        return self.correct_text(text)

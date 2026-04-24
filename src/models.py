"""Sentiment classification model classes."""

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer
from typing import Dict, Tuple
import logging

from .config import MODEL_NAME, MAX_LENGTH

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SentimentClassifier:
    """A sentiment classifier using pre-trained DistilBERT model."""
    
    def __init__(self, model_name: str = MODEL_NAME):
        """
        Initialize the sentiment classifier.
        
        Args:
            model_name: Name of the pre-trained model to use
        """
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.load_model()
    
    def load_model(self):
        """Load the pre-trained model and tokenizer."""
        try:
            logger.info(f"Loading model: {self.model_name}")
            self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model.eval()
            logger.info("Model loaded successfully!")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
    
    def predict(self, text: str) -> Tuple[str, Dict[str, float]]:
        """
        Predict sentiment for given text.
        
        Args:
            text: Input text to analyze
            
        Returns:
            Tuple of (prediction_label, confidence_scores)
        """
        if not text.strip():
            return "Please enter text.", {"negative": 0.0, "positive": 0.0}
        
        try:
            # Tokenize input
            encoded = self.tokenizer(
                text, 
                return_tensors="pt", 
                truncation=True, 
                max_length=MAX_LENGTH,
                padding=True
            )
            
            # Make prediction
            with torch.no_grad():
                logits = self.model(**encoded).logits
            
            # Convert to probabilities
            probs = torch.softmax(logits, dim=1).cpu().numpy()[0]
            
            # Format results
            label = "Positive ✅" if probs[1] > probs[0] else "Negative ❌"
            confidence = max(probs[0], probs[1])
            
            return f"{label} (Confidence: {confidence:.2%})", {
                "Negative": float(probs[0]), 
                "Positive": float(probs[1])
            }
            
        except Exception as e:
            logger.error(f"Error during prediction: {e}")
            return f"Error: {str(e)}", {"negative": 0.0, "positive": 0.0}
    
    def batch_predict(self, texts: list) -> list:
        """
        Predict sentiment for a batch of texts.
        
        Args:
            texts: List of input texts
            
        Returns:
            List of prediction results
        """
        results = []
        for text in texts:
            result = self.predict(text)
            results.append(result)
        return results
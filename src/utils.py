"""Utility functions for the sentiment analyzer."""

import re
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

def preprocess_text(text: str) -> str:
    """
    Preprocess text for sentiment analysis.
    
    Args:
        text: Raw input text
        
    Returns:
        Preprocessed text
    """
    if not isinstance(text, str):
        return str(text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Remove URLs
    text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    return text

def format_confidence(confidence: float) -> str:
    """
    Format confidence score for display.
    
    Args:
        confidence: Confidence score (0-1)
        
    Returns:
        Formatted confidence string
    """
    return f"{confidence:.2%}"

def get_sentiment_emoji(label: str) -> str:
    """
    Get emoji for sentiment label.
    
    Args:
        label: Sentiment label
        
    Returns:
        Corresponding emoji
    """
    emoji_map = {
        'positive': '😊',
        'negative': '😞',
        'neutral': '😐'
    }
    return emoji_map.get(label.lower(), '❓')

def validate_input(text: str, max_length: int = 1000) -> tuple:
    """
    Validate user input.
    
    Args:
        text: Input text
        max_length: Maximum allowed length
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or not text.strip():
        return False, "Please enter some text to analyze."
    
    if len(text) > max_length:
        return False, f"Text is too long. Maximum {max_length} characters allowed."
    
    return True, ""

def log_prediction(text: str, prediction: str, confidence: float):
    """
    Log prediction for monitoring.
    
    Args:
        text: Input text
        prediction: Prediction result
        confidence: Confidence score
    """
    logger.info(f"Prediction: {prediction} (Confidence: {confidence:.2f}) for text: {text[:50]}...")
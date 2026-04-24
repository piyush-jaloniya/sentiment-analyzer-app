"""Configuration settings for the sentiment analyzer."""

import os

# Model Configuration
MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"
MAX_LENGTH = 512

# Server Configuration
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 7860

# UI Configuration
TITLE = "🎬 Movie Sentiment Analyzer"
DESCRIPTION = ""  # Removed the description line

# Example texts for the interface
EXAMPLES = [
    ["This movie was absolutely fantastic! Great acting and storyline."],
    ["Terrible movie, waste of time. Poor acting and boring plot."],
    ["The movie was okay, not great but not bad either."],
    ["I loved the cinematography but the story was confusing."],
    ["Outstanding performance by the lead actor!"],
    ["Boring and predictable plot."]
]

# Paths
MODEL_CACHE_DIR = os.path.join(os.path.dirname(__file__), "..", "models_cache")
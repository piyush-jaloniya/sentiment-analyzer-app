"""Main Gradio application for sentiment analysis."""

import gradio as gr
import logging
from .models import SentimentClassifier
from .config import TITLE, DESCRIPTION, EXAMPLES, SERVER_HOST, SERVER_PORT
from .utils import preprocess_text, log_prediction

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the classifier
print("Initializing sentiment classifier...")
classifier = SentimentClassifier()

def analyze_sentiment(text: str):
    """
    Analyze sentiment of input text.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Tuple of (prediction_label, confidence_scores)
    """
    try:
        # Preprocess text
        processed_text = preprocess_text(text)
        
        # Get prediction
        prediction, scores = classifier.predict(processed_text)
        
        # Log the prediction
        confidence = max(scores.values()) if scores else 0
        log_prediction(processed_text, prediction, confidence)
        
        return prediction, scores
        
    except Exception as e:
        logger.error(f"Error in analyze_sentiment: {e}")
        return f"Error: {str(e)}", {"Error": 1.0}

# Create custom CSS for better styling
css = """
.gradio-container {
    font-family: 'Arial', sans-serif;
    max-width: 900px !important;
    margin: auto !important;
}

.title {
    text-align: center;
    color: #2c3e50;
    font-size: 2.5em;
    margin-bottom: 20px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
}

.input-box {
    border-radius: 15px !important;
    border: 2px solid #3498db !important;
    box-shadow: 0 4px 8px rgba(0,0,0,0.1) !important;
}

/* Fixed output styling for better visibility */
.output-box {
    border-radius: 15px !important;
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%) !important;
    color: #ffffff !important;
    padding: 20px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3) !important;
    border: 2px solid #3498db !important;
}

/* Enhanced sentiment result styling */
.sentiment-result {
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%) !important;
    color: #ffffff !important;
    border: 2px solid #3498db !important;
    border-radius: 15px !important;
    padding: 15px !important;
    font-size: 1.3em !important;
    font-weight: bold !important;
    text-align: center !important;
    box-shadow: 0 4px 12px rgba(52, 152, 219, 0.3) !important;
}

/* Enhanced confidence scores styling */
.confidence-scores {
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%) !important;
    color: #ffffff !important;
    border: 2px solid #e74c3c !important;
    border-radius: 15px !important;
    padding: 15px !important;
    box-shadow: 0 4px 12px rgba(231, 76, 60, 0.3) !important;
}

.confidence-scores .label-text {
    color: #ffffff !important;
    font-weight: bold !important;
}

/* Positive sentiment styling */
.sentiment-positive {
    color: #2ecc71 !important;
    font-weight: bold !important;
    font-size: 1.2em !important;
    text-shadow: 0 0 10px rgba(46, 204, 113, 0.5) !important;
}

/* Negative sentiment styling */
.sentiment-negative {
    color: #e74c3c !important;
    font-weight: bold !important;
    font-size: 1.2em !important;
    text-shadow: 0 0 10px rgba(231, 76, 60, 0.5) !important;
}

.example-box {
    background: #ecf0f1 !important;
    border-radius: 10px !important;
    padding: 10px !important;
    margin: 5px !important;
}

.footer {
    text-align: center;
    margin-top: 30px;
    color: #7f8c8d;
    font-size: 0.9em;
}

/* Fix for gradio components */
.gradio-textbox input, .gradio-textbox textarea {
    color: #2c3e50 !important;
    background: #ffffff !important;
}

/* Ensure labels are visible */
.gradio-label {
    color: #2c3e50 !important;
    font-weight: bold !important;
}
"""

def format_sentiment_output(text, scores):
    """Format the sentiment output with better styling"""
    if "Positive" in text:
        emoji = "😊"
        style_class = "sentiment-positive"
    elif "Negative" in text:
        emoji = "😔"  
        style_class = "sentiment-negative"
    else:
        emoji = "🤔"
        style_class = ""
    
    return f"{emoji} {text}", scores

def enhanced_analyze_sentiment(text: str):
    """Enhanced version with better output formatting"""
    result, scores = analyze_sentiment(text)
    return format_sentiment_output(result, scores)

# Create enhanced Gradio interface with Blocks for better control
with gr.Blocks(css=css, theme=gr.themes.Soft(), title="Movie Sentiment Analyzer") as demo:
    
    # Header
    gr.HTML("""
        <div style='text-align: center; margin-bottom: 30px;'>
            <h1 class='title'>🎬 Movie Sentiment Analyzer</h1>
            <p style='color: #7f8c8d; font-size: 1.1em; margin-top: -10px;'>
                Analyze the sentiment of movie reviews and text instantly
            </p>
        </div>
    """)
    
    with gr.Row():
        with gr.Column(scale=2):
            # Input section
            gr.HTML("<h3 style='color: #2c3e50; margin-bottom: 15px;'>📝 Enter Your Text</h3>")
            
            input_text = gr.Textbox(
                lines=6,
                placeholder="Type or paste your movie review here...\n\nExample: 'This movie was absolutely incredible! The cinematography was stunning and the acting was superb.'",
                label="",
                elem_classes=["input-box"],
                show_label=False
            )
            
            with gr.Row():
                analyze_btn = gr.Button(
                    "🔍 Analyze Sentiment", 
                    variant="primary",
                    size="lg",
                    elem_id="analyze-button"
                )
                clear_btn = gr.Button("🗑️ Clear", variant="secondary", size="lg")
        
        with gr.Column(scale=1):
            # Output section
            gr.HTML("<h3 style='color: #2c3e50; margin-bottom: 15px;'>📊 Results</h3>")
            
            sentiment_output = gr.Textbox(
                label="Sentiment Result",
                elem_classes=["sentiment-result"],
                interactive=False,
                show_label=True,
                container=True
            )
            
            confidence_output = gr.Label(
                label="Confidence Scores",
                num_top_classes=2,
                elem_classes=["confidence-scores"],
                container=True
            )
    
    # Examples section
    gr.HTML("""
        <div style='margin-top: 40px;'>
            <h3 style='color: #2c3e50; text-align: center; margin-bottom: 20px;'>
                💡 Try These Examples
            </h3>
        </div>
    """)
    
    gr.Examples(
        examples=EXAMPLES,
        inputs=input_text,
        outputs=[sentiment_output, confidence_output],
        fn=enhanced_analyze_sentiment,
        cache_examples=False,
        examples_per_page=6
    )
    
    # Footer
    gr.HTML("""
        <div class='footer'>
            <p>✨ Powered by DistilBERT • Built with Gradio • Real-time Analysis ✨</p>
        </div>
    """)
    
    # Button interactions
    analyze_btn.click(
        fn=enhanced_analyze_sentiment,
        inputs=input_text,
        outputs=[sentiment_output, confidence_output]
    )
    
    clear_btn.click(
        lambda: ("", "", {}),
        outputs=[input_text, sentiment_output, confidence_output]
    )

if __name__ == "__main__":
    logger.info("Starting Gradio interface...")
    logger.info(f"🚀 Opening browser automatically at http://{SERVER_HOST}:{SERVER_PORT}")
    demo.launch(
        server_name=SERVER_HOST,
        server_port=SERVER_PORT,
        show_api=False,
        share=False,  # Set to True if you want to create a public link
        inbrowser=True,  # Automatically open browser
        prevent_thread_lock=False,
        show_error=True,
        quiet=False
    )
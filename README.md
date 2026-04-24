# 🎬 Movie Sentiment Analyzer

A professional real-time sentiment analysis application for movie reviews using DistilBERT and Gradio with an enhanced dark theme UI.

## ✨ Features
- 🤖 **Pre-trained DistilBERT model** for accurate sentiment classification
- 🌐 **Beautiful dark-themed web interface** built with Gradio
- ⚡ **Real-time predictions** with confidence scores and visual feedback
- � **Auto-browser opening** - no manual URL copying needed
- 📊 **Color-coded results** with glowing effects for positive/negative sentiment
- 🎨 **Professional UI** with gradients, shadows, and modern styling
- 📱 **Responsive design** that works on all devices

## 🚀 Quick Start (Recommended)

### **Option 1: One-Command Setup & Run**
```powershell
# Windows PowerShell (recommended)
python -m venv .venv && .venv\Scripts\Activate.ps1 && pip install -r requirements.txt && python -m src.app
```

```bash
# Mac/Linux
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && python -m src.app
```

### **Option 2: Step-by-Step Setup**

#### **1. Prerequisites**
- Python 3.8+ installed
- Internet connection (for downloading the model first time)

#### **2. Download/Clone Project**
```bash
# If using Git
git clone <your-repo-url>
cd sentiment-analyzer-app

# OR download and extract the ZIP file
```

#### **3. Create Virtual Environment**
```powershell
# Windows PowerShell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

```bash
# Mac/Linux/Git Bash
python3 -m venv .venv
source .venv/bin/activate
```

#### **4. Install Dependencies**
```bash
pip install -r requirements.txt
```

#### **5. Run the Application**
```bash
python -m src.app
```

**🎉 That's it! Your browser will automatically open to http://127.0.0.1:7860**

## 📱 How to Use

1. **Text Input**: Enter your movie review or any text in the input box
2. **Analyze**: Click "🔍 Analyze Sentiment" or try the example texts
3. **View Results**: See sentiment prediction with confidence scores
4. **Try Examples**: Click on any example text to test instantly

### 🎯 Example Texts to Try
- "This movie was absolutely fantastic! Great acting and storyline."
- "Terrible movie, waste of time. Poor acting and boring plot."
- "The movie was okay, not great but not bad either."

## 🛠️ Troubleshooting

### **Common Issues & Solutions**

#### **Problem**: `ModuleNotFoundError` or import errors
```bash
# Solution: Ensure virtual environment is activated
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate   # Mac/Linux

# Then reinstall dependencies
pip install -r requirements.txt
```

#### **Problem**: Model download fails
```bash
# Solution: Check internet connection and try again
# The DistilBERT model (~268MB) downloads automatically on first run
```

#### **Problem**: Browser doesn't open automatically
```bash
# Solution: Manually open http://127.0.0.1:7860 in your browser
# Or check if another app is using port 7860
```

#### **Problem**: Port 7860 already in use
- Change port in `src/config.py`: `SERVER_PORT = 7861`
- Or kill existing process: `taskkill /f /im python.exe` (Windows)

## 🔧 Customization

### **Change Model**
Edit `src/config.py`:
```python
MODEL_NAME = "your-preferred-model-name"
```

### **Change Port/Host**
Edit `src/config.py`:
```python
SERVER_HOST = "0.0.0.0"  # For external access
SERVER_PORT = 8080       # Different port
```

### **Modify UI Theme**
Edit the CSS in `src/app.py` to customize colors, fonts, and styling.

## 📁 Project Structure
```
sentiment-analyzer-app/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── app.py               # Main Gradio application with enhanced UI
│   ├── models.py            # SentimentClassifier class
│   ├── utils.py             # Utility functions
│   └── config.py            # Configuration settings
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore              # Git ignore rules
└── .venv/                  # Virtual environment (created after setup)
```

## 🤖 Model Information
- **Base Model**: DistilBERT (distilbert-base-uncased-finetuned-sst-2-english)
- **Task**: Binary sentiment classification (Positive/Negative)
- **Training Dataset**: Stanford Sentiment Treebank (SST-2)
- **Model Size**: ~268MB (downloads automatically on first run)
- **Accuracy**: ~91% on SST-2 test set

## 🎨 UI Features
- **Dark Theme**: Professional dark gradient design
- **Auto-Browser**: Opens browser automatically on startup
- **Responsive**: Works on desktop, tablet, and mobile
- **Visual Feedback**: Color-coded results with glowing effects
- **Interactive Examples**: 6 pre-loaded example texts
- **Real-time Analysis**: Instant sentiment prediction

## 🚀 Performance
- **Fast Loading**: Model loads once, serves multiple requests
- **Real-time**: Predictions in milliseconds
- **Memory Efficient**: Uses DistilBERT (smaller than full BERT)
- **CPU Optimized**: Works well without GPU

## 📄 License
MIT License - Feel free to use and modify!

## 🤝 Contributing
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test
4. Submit a pull request

## 💡 Tips for Best Results
- **Longer texts** generally give more accurate predictions
- **Movie review style** text works best (the model was trained on movie reviews)
- **Clear sentiment expressions** help the model understand context
- **Try various examples** to see the model's capabilities

---

**✨ Enjoy analyzing sentiment with your professional Movie Sentiment Analyzer! ✨**

### Example Usage
```python
from src.models import SentimentClassifier

classifier = SentimentClassifier()
result = classifier.predict("This movie was fantastic!")
print(result)  # {'label': 'Positive', 'confidence': 0.95}
```

## Project Structure
```
sentiment-analyzer-app/
├── src/
│   ├── app.py          # Main Gradio application
│   ├── models.py       # Model classes and utilities
│   ├── utils.py        # Helper functions
│   └── config.py       # Configuration settings
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Model Information
- **Base Model:** DistilBERT (distilbert-base-uncased-finetuned-sst-2-english)
- **Task:** Binary sentiment classification (Positive/Negative)
- **Dataset:** Stanford Sentiment Treebank (SST-2)

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License
MIT License - see LICENSE file for details
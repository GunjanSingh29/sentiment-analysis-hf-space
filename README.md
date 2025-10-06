---
title: Sentiment Analysis Model
emoji: 🎭
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "4.8.0"
app_file: app.py
pinned: false
license: mit
short_description: A simple sentiment analysis model that classifies text as positive, negative, or neutral
---

# 🎭 Sentiment Analysis Model

A simple sentiment analysis model deployed on Hugging Face Spaces that classifies text as positive, negative, or neutral sentiment.

## 🚀 Features

- **Web Interface**: Interactive web UI for easy sentiment analysis
- **REST API**: Full API endpoints for programmatic access
- **Batch Processing**: Analyze multiple texts at once
- **Real-time Predictions**: Fast inference using TF-IDF + Naive Bayes
- **Confidence Scores**: Get probability distributions for each prediction

## 🏗️ Model Architecture

- **Algorithm**: TF-IDF Vectorization + Multinomial Naive Bayes
- **Features**: 1000 most frequent words with 1-2 gram combinations
- **Classes**: Positive, Negative, Neutral
- **Preprocessing**: Text cleaning, lowercase conversion, special character removal

## 🌐 Usage

### Web Interface
Visit the space URL to use the interactive web interface for sentiment analysis.

### API Usage
```python
import requests

# Single prediction
response = requests.post("https://GunjanSingh-sentiment-analysis-demo.hf.space/predict", 
                        json={"text": "I love this product!"})
result = response.json()
print(f"Sentiment: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2f}")
```

## 📊 Example Predictions

| Text | Prediction | Confidence |
|------|------------|------------|
| "I love this product!" | positive | 0.85 |
| "This is terrible." | negative | 0.92 |
| "It's okay, nothing special." | neutral | 0.78 |

---

**Note**: This is a demonstration model trained on limited sample data.
"""
FastAPI application for Hugging Face Space deployment
Provides both web interface and API endpoints for sentiment analysis
"""

import os
import pickle
from typing import Dict, List
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import pandas as pd

# Import our model
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from models.sentiment_model import SentimentClassifier, create_sample_data


# Initialize FastAPI app
app = FastAPI(
    title="Sentiment Analysis API",
    description="A simple sentiment analysis model deployed on Hugging Face Spaces",
    version="1.0.0"
)

# Global model variable
model = None


class TextInput(BaseModel):
    text: str


class PredictionResponse(BaseModel):
    text: str
    prediction: str
    confidence: float
    probabilities: Dict[str, float]


class BatchPredictionRequest(BaseModel):
    texts: List[str]


class BatchPredictionResponse(BaseModel):
    predictions: List[PredictionResponse]


def load_model():
    """Load the trained model."""
    global model
    try:
        model_path = os.path.join(os.path.dirname(__file__), '..', 'models', 'sentiment_model.pkl')
        if os.path.exists(model_path):
            model = SentimentClassifier()
            model.load_model(model_path)
            print("Model loaded successfully!")
        else:
            print("Model file not found. Training new model...")
            # Train a new model if file doesn't exist
            texts, labels = create_sample_data()
            model = SentimentClassifier()
            model.train(texts, labels)
            model.save_model(model_path)
            print("New model trained and saved!")
    except Exception as e:
        print(f"Error loading model: {e}")
        # Fallback: train a new model
        texts, labels = create_sample_data()
        model = SentimentClassifier()
        model.train(texts, labels)
        print("Fallback model trained!")


@app.on_event("startup")
async def startup_event():
    """Load model on startup."""
    load_model()


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the web interface."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sentiment Analysis Demo</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 8px;
                font-weight: 600;
                color: #555;
            }
            textarea {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 16px;
                resize: vertical;
                min-height: 100px;
                box-sizing: border-box;
            }
            textarea:focus {
                outline: none;
                border-color: #667eea;
            }
            button {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                cursor: pointer;
                transition: transform 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
            }
            button:disabled {
                opacity: 0.6;
                cursor: not-allowed;
                transform: none;
            }
            .result {
                margin-top: 20px;
                padding: 20px;
                border-radius: 8px;
                display: none;
            }
            .result.positive {
                background-color: #d4edda;
                border: 1px solid #c3e6cb;
                color: #155724;
            }
            .result.negative {
                background-color: #f8d7da;
                border: 1px solid #f5c6cb;
                color: #721c24;
            }
            .result.neutral {
                background-color: #d1ecf1;
                border: 1px solid #bee5eb;
                color: #0c5460;
            }
            .prediction {
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 10px;
            }
            .confidence {
                font-size: 14px;
                opacity: 0.8;
            }
            .probabilities {
                margin-top: 15px;
                font-size: 14px;
            }
            .prob-bar {
                background-color: #e9ecef;
                border-radius: 4px;
                overflow: hidden;
                margin: 5px 0;
                height: 20px;
            }
            .prob-fill {
                height: 100%;
                transition: width 0.3s ease;
            }
            .loading {
                display: none;
                text-align: center;
                color: #666;
            }
            .api-info {
                margin-top: 30px;
                padding: 20px;
                background-color: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #667eea;
            }
            .api-info h3 {
                margin-top: 0;
                color: #333;
            }
            .code {
                background-color: #2d3748;
                color: #e2e8f0;
                padding: 15px;
                border-radius: 5px;
                font-family: 'Courier New', monospace;
                font-size: 14px;
                overflow-x: auto;
                margin: 10px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎭 Sentiment Analysis Demo</h1>
            <p style="text-align: center; color: #666; margin-bottom: 30px;">
                Enter some text below to analyze its sentiment
            </p>
            
            <div class="form-group">
                <label for="textInput">Text to Analyze:</label>
                <textarea id="textInput" placeholder="Enter your text here... (e.g., 'I love this product!')"></textarea>
            </div>
            
            <button onclick="analyzeSentiment()" id="analyzeBtn">Analyze Sentiment</button>
            
            <div class="loading" id="loading">
                <p>🔄 Analyzing sentiment...</p>
            </div>
            
            <div class="result" id="result">
                <div class="prediction" id="prediction"></div>
                <div class="confidence" id="confidence"></div>
                <div class="probabilities" id="probabilities"></div>
            </div>
            
            <div class="api-info">
                <h3>🔗 API Usage</h3>
                <p>You can also use this model via API:</p>
                <div class="code">
POST /predict<br>
Content-Type: application/json<br><br>
{"text": "Your text here"}
                </div>
                <p>Or try the interactive API docs at: <a href="/docs" target="_blank">/docs</a></p>
            </div>
        </div>

        <script>
            async function analyzeSentiment() {
                const textInput = document.getElementById('textInput');
                const resultDiv = document.getElementById('result');
                const loadingDiv = document.getElementById('loading');
                const analyzeBtn = document.getElementById('analyzeBtn');
                
                const text = textInput.value.trim();
                if (!text) {
                    alert('Please enter some text to analyze!');
                    return;
                }
                
                // Show loading state
                loadingDiv.style.display = 'block';
                resultDiv.style.display = 'none';
                analyzeBtn.disabled = true;
                
                try {
                    const response = await fetch('/predict', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({text: text})
                    });
                    
                    if (!response.ok) {
                        throw new Error('Failed to analyze sentiment');
                    }
                    
                    const data = await response.json();
                    displayResult(data);
                    
                } catch (error) {
                    alert('Error analyzing sentiment: ' + error.message);
                } finally {
                    loadingDiv.style.display = 'none';
                    analyzeBtn.disabled = false;
                }
            }
            
            function displayResult(data) {
                const resultDiv = document.getElementById('result');
                const predictionDiv = document.getElementById('prediction');
                const confidenceDiv = document.getElementById('confidence');
                const probabilitiesDiv = document.getElementById('probabilities');
                
                // Update prediction
                const sentiment = data.prediction;
                const emoji = sentiment === 'positive' ? '😊' : sentiment === 'negative' ? '😞' : '😐';
                predictionDiv.textContent = `${emoji} ${sentiment.toUpperCase()} Sentiment`;
                
                // Update confidence
                confidenceDiv.textContent = `Confidence: ${(data.confidence * 100).toFixed(1)}%`;
                
                // Update probabilities
                let probHTML = '<strong>Probabilities:</strong><br>';
                for (const [sentiment, prob] of Object.entries(data.probabilities)) {
                    const percentage = (prob * 100).toFixed(1);
                    probHTML += `
                        <div style="margin: 5px 0;">
                            <div style="display: flex; justify-content: space-between; margin-bottom: 2px;">
                                <span>${sentiment}:</span>
                                <span>${percentage}%</span>
                            </div>
                            <div class="prob-bar">
                                <div class="prob-fill" style="width: ${percentage}%; background-color: ${getColor(sentiment)};"></div>
                            </div>
                        </div>
                    `;
                }
                probabilitiesDiv.innerHTML = probHTML;
                
                // Show result with appropriate styling
                resultDiv.className = `result ${sentiment}`;
                resultDiv.style.display = 'block';
            }
            
            function getColor(sentiment) {
                switch(sentiment) {
                    case 'positive': return '#28a745';
                    case 'negative': return '#dc3545';
                    case 'neutral': return '#17a2b8';
                    default: return '#6c757d';
                }
            }
            
            // Allow Enter key to trigger analysis
            document.getElementById('textInput').addEventListener('keypress', function(e) {
                if (e.key === 'Enter' && e.ctrlKey) {
                    analyzeSentiment();
                }
            });
        </script>
    </body>
    </html>
    """
    return html_content


@app.post("/predict", response_model=PredictionResponse)
async def predict_sentiment(input_data: TextInput):
    """Predict sentiment for a single text."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        result = model.predict(input_data.text)
        return PredictionResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@app.post("/predict/batch", response_model=BatchPredictionResponse)
async def predict_batch_sentiment(request: BatchPredictionRequest):
    """Predict sentiment for multiple texts."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        predictions = []
        for text in request.texts:
            result = model.predict(text)
            predictions.append(PredictionResponse(**result))
        
        return BatchPredictionResponse(predictions=predictions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction failed: {str(e)}")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "version": "1.0.0"
    }


@app.get("/model/info")
async def model_info():
    """Get information about the model."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    return {
        "model_type": "Sentiment Classifier",
        "algorithm": "TF-IDF + Multinomial Naive Bayes",
        "classes": model.classes,
        "description": "Simple sentiment analysis model trained on sample data"
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)

# Sentiment Analysis Model - Hugging Face Space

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

## 📁 Project Structure

```
hf-space-deployment/
├── app/
│   └── main.py              # FastAPI application
├── models/
│   ├── sentiment_model.py   # Model definition and training
│   └── sentiment_model.pkl  # Trained model (generated)
├── data/                    # Training data and samples
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── .gitignore              # Git ignore rules
```

## 🛠️ Local Development

### Prerequisites

- Python 3.8+
- pip or conda

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd hf-space-deployment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Train the model (optional - model will auto-train if not found):
```bash
python models/sentiment_model.py
```

4. Run the application:
```bash
python app/main.py
```

5. Open your browser to `http://localhost:7860`

## 🌐 API Usage

### Single Prediction

```bash
curl -X POST "http://localhost:7860/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "I love this product!"}'
```

Response:
```json
{
  "text": "I love this product!",
  "prediction": "positive",
  "confidence": 0.85,
  "probabilities": {
    "negative": 0.05,
    "neutral": 0.10,
    "positive": 0.85
  }
}
```

### Batch Prediction

```bash
curl -X POST "http://localhost:7860/predict/batch" \
     -H "Content-Type: application/json" \
     -d '{"texts": ["Great product!", "Terrible experience", "It\'s okay"]}'
```

### Health Check

```bash
curl http://localhost:7860/health
```

### Model Information

```bash
curl http://localhost:7860/model/info
```

## 🚀 Hugging Face Spaces Deployment

### Method 1: Using Hugging Face Hub

1. **Create a new Space**:
   - Go to [Hugging Face Spaces](https://huggingface.co/new-space)
   - Choose "Gradio" as SDK
   - Set visibility to Public
   - Name your space (e.g., `sentiment-analysis-demo`)

2. **Upload your code**:
   ```bash
   # Install huggingface_hub
   pip install huggingface_hub
   
   # Login to Hugging Face
   huggingface-cli login
   
   # Clone your space
   git clone https://huggingface.co/spaces/<your-username>/<your-space-name>
   
   # Copy your files
   cp -r hf-space-deployment/* <your-space-name>/
   
   # Commit and push
   cd <your-space-name>
   git add .
   git commit -m "Initial deployment"
   git push
   ```

### Method 2: Direct Git Repository

1. **Push to GitHub**:
   ```bash
   cd hf-space-deployment
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```

2. **Connect to Hugging Face**:
   - Create a new Space on Hugging Face
   - Choose "Repository" option
   - Enter your GitHub repository URL
   - Set the main file to `app/main.py`

### Method 3: Using Gradio (Alternative)

If you prefer Gradio interface, create a `gradio_app.py` file:

```python
import gradio as gr
from app.main import model
import sys
import os

sys.path.append(os.path.dirname(__file__))

def predict_sentiment(text):
    if model is None:
        return "Model not loaded", 0.0
    result = model.predict(text)
    return result['prediction'], result['confidence']

iface = gr.Interface(
    fn=predict_sentiment,
    inputs="text",
    outputs=["text", "number"],
    title="Sentiment Analysis",
    description="Enter text to analyze its sentiment"
)

iface.launch()
```

## 🔧 Configuration

### Environment Variables

- `PORT`: Port number (default: 7860)
- `HOST`: Host address (default: 0.0.0.0)

### Model Customization

To retrain the model with your own data:

1. Update the `create_sample_data()` function in `models/sentiment_model.py`
2. Run `python models/sentiment_model.py`
3. The new model will be saved automatically

## 📊 Performance

- **Training Time**: < 1 second on sample data
- **Inference Time**: < 10ms per prediction
- **Memory Usage**: ~10MB for model + dependencies
- **Accuracy**: ~85% on sample data (for demonstration)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Support

If you encounter any issues:

1. Check the [API documentation](http://localhost:7860/docs) when running locally
2. Review the logs in Hugging Face Spaces
3. Open an issue on GitHub

## 🔗 Links

- [Hugging Face Spaces](https://huggingface.co/spaces)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Scikit-learn Documentation](https://scikit-learn.org/)

---

**Note**: This is a demonstration model trained on limited sample data. For production use, consider training on larger, domain-specific datasets.

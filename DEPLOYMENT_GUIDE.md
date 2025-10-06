# 🚀 Hugging Face Spaces Deployment Guide

This guide will help you deploy your sentiment analysis model to Hugging Face Spaces and create a GitHub repository.

## 📋 Prerequisites

1. **Hugging Face Account**: Sign up at [huggingface.co](https://huggingface.co)
2. **GitHub Account**: Sign up at [github.com](https://github.com)
3. **Git**: Install Git from [git-scm.com](https://git-scm.com)
4. **Python 3.8+**: Ensure Python is installed

## 🔧 Setup Steps

### Step 1: Install Required Tools

```bash
# Install Hugging Face Hub
pip install huggingface_hub

# Login to Hugging Face (you'll need your access token)
huggingface-cli login
```

### Step 2: Test Your Model Locally

```bash
# Navigate to the project directory
cd hf-space-deployment

# Install dependencies
pip install -r requirements.txt

# Train the model (if needed)
python models/sentiment_model.py

# Test the FastAPI application
python app/main.py
```

Visit `http://localhost:7860` to test the web interface.

### Step 3: Deploy to Hugging Face Spaces

#### Option A: Using the Deployment Script (Recommended)

```bash
# Make the script executable (Linux/Mac)
chmod +x deploy.sh

# Run the deployment script
./deploy.sh
```

#### Option B: Manual Deployment

1. **Create a new Space**:
   - Go to [Hugging Face Spaces](https://huggingface.co/new-space)
   - Choose "Gradio" as SDK
   - Set visibility to Public
   - Name your space (e.g., `sentiment-analysis-demo`)

2. **Clone your space**:
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   cd YOUR_SPACE_NAME
   ```

3. **Copy your files**:
   ```bash
   cp -r ../hf-space-deployment/* .
   ```

4. **Commit and push**:
   ```bash
   git add .
   git commit -m "Deploy sentiment analysis model"
   git push
   ```

### Step 4: Create GitHub Repository

1. **Create a new repository on GitHub**:
   - Go to [GitHub](https://github.com/new)
   - Name your repository (e.g., `sentiment-analysis-hf-space`)
   - Make it public
   - Don't initialize with README (we already have one)

2. **Connect your local repository**:
   ```bash
   # In the hf-space-deployment directory
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

## 🌐 Deployment Options

### Option 1: FastAPI (Recommended for API usage)

Your model is deployed with FastAPI, providing:
- Web interface at the root URL
- REST API endpoints at `/predict`
- Interactive API docs at `/docs`
- Health check at `/health`

### Option 2: Gradio (Alternative UI)

If you prefer Gradio interface:
1. Rename `gradio_app.py` to `app.py`
2. Update your Hugging Face Space to use the new app.py

## 📊 API Usage Examples

### Web Interface
Visit your space URL to use the interactive web interface.

### REST API

#### Single Prediction
```bash
curl -X POST "https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space/predict" \
     -H "Content-Type: application/json" \
     -d '{"text": "I love this product!"}'
```

#### Batch Prediction
```bash
curl -X POST "https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space/predict/batch" \
     -H "Content-Type: application/json" \
     -d '{"texts": ["Great product!", "Terrible experience", "It'\''s okay"]}'
```

#### Health Check
```bash
curl "https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space/health"
```

### Python Client
```python
import requests

# Your space URL
SPACE_URL = "https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space"

# Single prediction
response = requests.post(f"{SPACE_URL}/predict", 
                        json={"text": "I love this product!"})
result = response.json()
print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.2f}")

# Batch prediction
texts = ["Great product!", "Terrible experience", "It's okay"]
response = requests.post(f"{SPACE_URL}/predict/batch", 
                        json={"texts": texts})
results = response.json()
for pred in results['predictions']:
    print(f"'{pred['text']}' -> {pred['prediction']}")
```

## 🔍 Monitoring and Debugging

### Check Space Status
1. Visit your Hugging Face Space
2. Check the "Logs" tab for any errors
3. Monitor the "Metrics" tab for usage statistics

### Common Issues

1. **Model not loading**: Check that `sentiment_model.pkl` exists
2. **Dependencies missing**: Verify `requirements.txt` is complete
3. **Port issues**: Ensure your app uses port 7860
4. **Memory issues**: Monitor space usage in Hugging Face

### Debugging Locally
```bash
# Run with debug mode
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 7860

# Check model loading
python -c "from models.sentiment_model import train_and_save_model; train_and_save_model()"
```

## 📈 Performance Optimization

### Model Optimization
- Use smaller vocabulary size for faster inference
- Consider using ONNX for better performance
- Implement caching for repeated predictions

### API Optimization
- Add request rate limiting
- Implement response caching
- Use async processing for batch requests

## 🔄 Updating Your Model

1. **Retrain the model**:
   ```bash
   python models/sentiment_model.py
   ```

2. **Commit changes**:
   ```bash
   git add .
   git commit -m "Update model"
   git push
   ```

3. **Hugging Face will automatically rebuild** your space

## 📝 Customization

### Adding New Features
1. Modify `app/main.py` for new endpoints
2. Update `models/sentiment_model.py` for model changes
3. Add new dependencies to `requirements.txt`

### Styling the Web Interface
1. Edit the HTML/CSS in the `read_root()` function in `app/main.py`
2. Use the Gradio interface in `gradio_app.py` for easier styling

### Environment Variables
Add environment variables in your Hugging Face Space settings:
- `MODEL_PATH`: Custom model file path
- `MAX_BATCH_SIZE`: Maximum batch size for predictions
- `CACHE_SIZE`: Response cache size

## 🆘 Troubleshooting

### Space Won't Start
1. Check the logs in Hugging Face
2. Verify all dependencies are in `requirements.txt`
3. Ensure `app.py` is the main entry point

### API Not Working
1. Test locally first
2. Check CORS settings if calling from browser
3. Verify the correct URL format

### Model Predictions Are Wrong
1. Check training data quality
2. Verify preprocessing steps
3. Test with known examples

## 📞 Support

- **Hugging Face Documentation**: [hf.co/docs/hub/spaces](https://hf.co/docs/hub/spaces)
- **FastAPI Documentation**: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- **GitHub Issues**: Create an issue in your repository

## 🎉 Congratulations!

Once deployed, your sentiment analysis model will be available at:
- **Web Interface**: `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`
- **API**: `https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space/predict`
- **Documentation**: `https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space/docs`

Share your model with the community and start receiving feedback! 🚀

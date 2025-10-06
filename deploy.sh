#!/bin/bash

# Deployment script for Hugging Face Spaces
# This script helps you deploy your sentiment analysis model to Hugging Face Spaces

set -e

echo "🚀 Starting deployment to Hugging Face Spaces..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if huggingface_hub is installed
if ! python -c "import huggingface_hub" 2>/dev/null; then
    print_warning "huggingface_hub not found. Installing..."
    pip install huggingface_hub
fi

# Check if user is logged in
if ! huggingface-cli whoami >/dev/null 2>&1; then
    print_error "You are not logged in to Hugging Face. Please run: huggingface-cli login"
    exit 1
fi

USERNAME=$(huggingface-cli whoami)
print_success "Logged in as: $USERNAME"

# Get space name from user
read -p "Enter the name for your Hugging Face Space (e.g., sentiment-analysis-demo): " SPACE_NAME

if [ -z "$SPACE_NAME" ]; then
    print_error "Space name cannot be empty"
    exit 1
fi

SPACE_URL="https://huggingface.co/spaces/$USERNAME/$SPACE_NAME"

print_status "Creating/updating space: $SPACE_URL"

# Create or clone the space
if [ -d "$SPACE_NAME" ]; then
    print_status "Directory $SPACE_NAME already exists. Updating..."
    cd "$SPACE_NAME"
    git pull origin main
else
    print_status "Creating new space..."
    
    # Try to clone existing space first
    if git clone "https://huggingface.co/spaces/$USERNAME/$SPACE_NAME" 2>/dev/null; then
        print_success "Cloned existing space"
        cd "$SPACE_NAME"
    else
        print_status "Creating new space..."
        
        # Create new space using huggingface_hub
        python -c "
from huggingface_hub import create_repo
try:
    create_repo('$SPACE_NAME', repo_type='space', exist_ok=True)
    print('Space created successfully!')
except Exception as e:
    print(f'Error creating space: {e}')
    exit(1)
"
        
        # Clone the newly created space
        git clone "https://huggingface.co/spaces/$USERNAME/$SPACE_NAME"
        cd "$SPACE_NAME"
    fi
fi

# Copy files to the space directory
print_status "Copying files..."

# Copy all files except .git
cp -r ../app .
cp -r ../models .
cp ../requirements.txt .
cp ../README.md .
cp ../gradio_app.py .
cp ../Dockerfile .
cp ../.gitignore .

# Create app.py for Hugging Face Spaces (entry point)
cat > app.py << 'EOF'
"""
Entry point for Hugging Face Spaces
This file is required by Hugging Face Spaces and should be named app.py
"""

import os
import sys

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import and run the main application
from app.main import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
EOF

# Train the model if needed
print_status "Training model..."
python -c "
import sys
import os
sys.path.append('.')
from models.sentiment_model import train_and_save_model
train_and_save_model()
"

# Commit and push changes
print_status "Committing changes..."
git add .
git commit -m "Deploy sentiment analysis model" || true

print_status "Pushing to Hugging Face..."
git push origin main

print_success "🎉 Deployment completed successfully!"
print_success "Your model is now live at: $SPACE_URL"

# Provide next steps
echo ""
print_status "Next steps:"
echo "1. Visit your space: $SPACE_URL"
echo "2. Wait a few minutes for the build to complete"
echo "3. Test your model using the web interface or API"
echo ""
print_status "API endpoints available:"
echo "- GET  /health"
echo "- POST /predict"
echo "- POST /predict/batch"
echo "- GET  /docs (API documentation)"
echo ""
print_status "Example API usage:"
echo "curl -X POST '$SPACE_URL/predict' \\"
echo "     -H 'Content-Type: application/json' \\"
echo "     -d '{\"text\": \"I love this product!\"}'"

# Clean up
cd ..
print_status "Cleaning up temporary files..."
# Remove the cloned directory if it was created for this deployment
if [ -d "$SPACE_NAME" ]; then
    rm -rf "$SPACE_NAME"
fi

print_success "Deployment script completed! 🚀"

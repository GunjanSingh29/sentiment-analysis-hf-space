"""
Test script for the sentiment analysis model
Run this to verify everything is working correctly before deployment
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_model():
    """Test the sentiment analysis model."""
    print("🧪 Testing Sentiment Analysis Model...")
    
    try:
        # Import the model
        from models.sentiment_model import SentimentClassifier, create_sample_data
        print("✅ Model import successful")
        
        # Create and train model
        classifier = SentimentClassifier()
        texts, labels = create_sample_data()
        
        print("📊 Training model...")
        results = classifier.train(texts, labels)
        print(f"✅ Training completed with accuracy: {results['training_accuracy']:.3f}")
        
        # Test predictions
        test_cases = [
            "I love this product!",
            "This is terrible.",
            "It's okay, nothing special.",
            "Absolutely amazing!",
            "Worst experience ever."
        ]
        
        print("\n🔍 Testing predictions:")
        for text in test_cases:
            result = classifier.predict(text)
            print(f"  '{text}' -> {result['prediction']} (confidence: {result['confidence']:.3f})")
        
        print("\n✅ All tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_api():
    """Test the FastAPI application."""
    print("\n🌐 Testing FastAPI Application...")
    
    try:
        from app.main import app
        print("✅ FastAPI app import successful")
        
        # Test model loading
        from app.main import load_model
        load_model()
        print("✅ Model loading successful")
        
        print("✅ API tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

def test_dependencies():
    """Test that all dependencies are available."""
    print("\n📦 Testing Dependencies...")
    
    required_packages = [
        'fastapi',
        'uvicorn',
        'pydantic',
        'sklearn',
        'numpy',
        'pandas'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies available!")
        return True

def main():
    """Run all tests."""
    print("🚀 Sentiment Analysis Model Test Suite")
    print("=" * 50)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Model", test_model),
        ("API", test_api)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} Test {'='*20}")
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print(f"\n{'='*50}")
    print("📊 Test Results Summary:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"  {test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 ALL TESTS PASSED! Ready for deployment! 🚀")
        print("\nNext steps:")
        print("1. Run: python app/main.py")
        print("2. Visit: http://localhost:7860")
        print("3. Deploy to Hugging Face Spaces using deploy.sh")
    else:
        print("❌ Some tests failed. Please fix the issues before deployment.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

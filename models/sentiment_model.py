"""
Simple Sentiment Analysis Model for Hugging Face Space Deployment
This model classifies text as positive, negative, or neutral sentiment.
"""

import pickle
import re
from typing import Dict, List, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split


class SentimentClassifier:
    """Simple sentiment classification model using TF-IDF and Naive Bayes."""
    
    def __init__(self):
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=1000,
                stop_words='english',
                ngram_range=(1, 2)
            )),
            ('classifier', MultinomialNB())
        ])
        self.classes = ['negative', 'neutral', 'positive']
        
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text."""
        # Convert to lowercase
        text = text.lower()
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def train(self, texts: List[str], labels: List[str]) -> Dict[str, float]:
        """Train the sentiment classifier."""
        # Preprocess texts
        processed_texts = [self.preprocess_text(text) for text in texts]
        
        # Train model
        self.model.fit(processed_texts, labels)
        
        # Calculate accuracy on training data
        predictions = self.model.predict(processed_texts)
        accuracy = np.mean(predictions == labels)
        
        return {"training_accuracy": accuracy}
    
    def predict(self, text: str) -> Dict[str, float]:
        """Predict sentiment of a single text."""
        processed_text = self.preprocess_text(text)
        
        # Get prediction probabilities
        probabilities = self.model.predict_proba([processed_text])[0]
        
        # Get prediction
        prediction_idx = np.argmax(probabilities)
        prediction = self.classes[prediction_idx]
        confidence = probabilities[prediction_idx]
        
        return {
            "text": text,
            "prediction": prediction,
            "confidence": float(confidence),
            "probabilities": {
                class_name: float(prob) 
                for class_name, prob in zip(self.classes, probabilities)
            }
        }
    
    def save_model(self, filepath: str):
        """Save the trained model."""
        with open(filepath, 'wb') as f:
            pickle.dump(self.model, f)
    
    def load_model(self, filepath: str):
        """Load a trained model."""
        with open(filepath, 'rb') as f:
            self.model = pickle.load(f)


def create_sample_data() -> Tuple[List[str], List[str]]:
    """Create sample training data for sentiment analysis."""
    sample_texts = [
        "I love this product! It's amazing and works perfectly.",
        "This is terrible. I hate it so much, worst purchase ever.",
        "The product is okay, nothing special but gets the job done.",
        "Absolutely fantastic! Best thing I've ever bought.",
        "This is the worst experience I've had with a product.",
        "It's fine, I guess. Not great but not terrible either.",
        "I'm so happy with this purchase! Highly recommended.",
        "Completely disappointed. This doesn't work at all.",
        "Average product. Does what it's supposed to do.",
        "Outstanding quality! Exceeded all my expectations.",
        "Waste of money. This product is completely useless.",
        "Pretty good overall. Satisfied with the purchase.",
        "This is absolutely horrible! Don't waste your time.",
        "Great value for money. I'm very pleased.",
        "Not impressed. The quality could be much better.",
        "Excellent service and product. Will buy again.",
        "This is rubbish. Completely broken and unusable.",
        "Decent enough. Nothing to complain about.",
        "Perfect! Exactly what I was looking for.",
        "Very poor quality. Would not recommend to anyone."
    ]
    
    sample_labels = [
        "positive", "negative", "neutral", "positive", "negative",
        "neutral", "positive", "negative", "neutral", "positive",
        "negative", "neutral", "negative", "positive", "neutral",
        "positive", "negative", "neutral", "positive", "negative"
    ]
    
    return sample_texts, sample_labels


def train_and_save_model():
    """Train the model and save it."""
    # Create and train model
    classifier = SentimentClassifier()
    texts, labels = create_sample_data()
    
    print("Training sentiment classifier...")
    results = classifier.train(texts, labels)
    print(f"Training accuracy: {results['training_accuracy']:.3f}")
    
    # Save model
    classifier.save_model('models/sentiment_model.pkl')
    print("Model saved to models/sentiment_model.pkl")
    
    # Test the model
    test_text = "I love this amazing product!"
    result = classifier.predict(test_text)
    print(f"Test prediction: {result}")
    
    return classifier


if __name__ == "__main__":
    train_and_save_model()

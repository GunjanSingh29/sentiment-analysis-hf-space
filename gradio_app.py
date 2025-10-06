"""
Alternative Gradio interface for Hugging Face Spaces
This provides a simple Gradio UI as an alternative to the FastAPI web interface
"""

import gradio as gr
import sys
import os
import pickle

# Add the parent directory to the path
sys.path.append(os.path.dirname(__file__))

try:
    from models.sentiment_model import SentimentClassifier, create_sample_data
except ImportError:
    # Fallback if model module is not available
    SentimentClassifier = None


class GradioSentimentApp:
    """Gradio interface for sentiment analysis."""
    
    def __init__(self):
        self.model = None
        self.load_model()
    
    def load_model(self):
        """Load or create the sentiment model."""
        try:
            model_path = os.path.join('models', 'sentiment_model.pkl')
            if os.path.exists(model_path):
                self.model = SentimentClassifier()
                self.model.load_model(model_path)
                print("Model loaded successfully!")
            else:
                print("Model file not found. Creating new model...")
                if SentimentClassifier:
                    texts, labels = create_sample_data()
                    self.model = SentimentClassifier()
                    self.model.train(texts, labels)
                    # Save the model
                    os.makedirs('models', exist_ok=True)
                    self.model.save_model(model_path)
                    print("New model created and saved!")
                else:
                    print("SentimentClassifier not available!")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = None
    
    def predict_sentiment(self, text):
        """Predict sentiment for the given text."""
        if self.model is None:
            return "Model not loaded", 0.0, {}
        
        if not text.strip():
            return "Please enter some text", 0.0, {}
        
        try:
            result = self.model.predict(text)
            prediction = result['prediction']
            confidence = result['confidence']
            probabilities = result['probabilities']
            
            return prediction, confidence, probabilities
        except Exception as e:
            return f"Error: {str(e)}", 0.0, {}
    
    def create_interface(self):
        """Create the Gradio interface."""
        
        def analyze_text(text):
            prediction, confidence, probabilities = self.predict_sentiment(text)
            
            if isinstance(probabilities, dict):
                prob_text = "\n".join([
                    f"{sentiment.capitalize()}: {prob:.3f} ({prob*100:.1f}%)"
                    for sentiment, prob in probabilities.items()
                ])
            else:
                prob_text = "Probabilities not available"
            
            return (
                prediction,
                f"{confidence:.3f} ({confidence*100:.1f}%)",
                prob_text
            )
        
        # Create the interface
        with gr.Blocks(
            title="Sentiment Analysis",
            theme=gr.themes.Soft(),
            css="""
            .gradio-container {
                max-width: 800px !important;
                margin: auto !important;
            }
            """
        ) as interface:
            
            gr.Markdown("""
            # 🎭 Sentiment Analysis Demo
            
            Enter text below to analyze its sentiment. The model will classify your text as **positive**, **negative**, or **neutral**.
            """)
            
            with gr.Row():
                with gr.Column():
                    text_input = gr.Textbox(
                        label="Text to Analyze",
                        placeholder="Enter your text here... (e.g., 'I love this product!')",
                        lines=4,
                        max_lines=10
                    )
                    
                    analyze_btn = gr.Button(
                        "Analyze Sentiment",
                        variant="primary",
                        size="lg"
                    )
                
                with gr.Column():
                    prediction_output = gr.Textbox(
                        label="Prediction",
                        interactive=False
                    )
                    
                    confidence_output = gr.Textbox(
                        label="Confidence",
                        interactive=False
                    )
                    
                    probabilities_output = gr.Textbox(
                        label="Probabilities",
                        lines=3,
                        interactive=False
                    )
            
            # Examples
            gr.Markdown("### 💡 Examples")
            examples = [
                "I love this product! It's amazing!",
                "This is terrible. I hate it.",
                "The product is okay, nothing special.",
                "Absolutely fantastic! Best purchase ever.",
                "Completely disappointed. This doesn't work.",
                "It's fine, I guess. Not great but not terrible."
            ]
            
            gr.Examples(
                examples=examples,
                inputs=text_input,
                label="Click an example to try it"
            )
            
            # API Information
            gr.Markdown("""
            ### 🔗 API Access
            
            This model is also available via REST API:
            
            **Endpoint**: `POST /predict`
            
            **Request**:
            ```json
            {
                "text": "Your text here"
            }
            ```
            
            **Response**:
            ```json
            {
                "text": "Your text here",
                "prediction": "positive",
                "confidence": 0.85,
                "probabilities": {
                    "negative": 0.05,
                    "neutral": 0.10,
                    "positive": 0.85
                }
            }
            ```
            """)
            
            # Event handlers
            analyze_btn.click(
                fn=analyze_text,
                inputs=text_input,
                outputs=[prediction_output, confidence_output, probabilities_output]
            )
            
            # Also trigger on Enter key
            text_input.submit(
                fn=analyze_text,
                inputs=text_input,
                outputs=[prediction_output, confidence_output, probabilities_output]
            )
        
        return interface


def main():
    """Main function to run the Gradio app."""
    app = GradioSentimentApp()
    interface = app.create_interface()
    
    # Launch the interface
    interface.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )


if __name__ == "__main__":
    main()

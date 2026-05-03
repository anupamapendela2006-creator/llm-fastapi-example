from transformers import pipeline
import os

# This points directly to the folder seen in your screenshot
model_path = os.path.join(os.path.dirname(__file__), "fine_tuned_model")

# Load your custom fine-tuned model
print(f"--- Loading LOCAL fine-tuned model from {model_path} ---")
sa_pipeline = pipeline("sentiment-analysis", model=model_path, tokenizer=model_path)

def query_index(question: str):
    # This is a placeholder for your Search/QA logic
    return f"Response to: {question}"
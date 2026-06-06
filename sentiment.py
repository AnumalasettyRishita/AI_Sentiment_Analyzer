from transformers import pipeline

# Load AI model
classifier = pipeline("sentiment-analysis")

# Function to analyze text
def analyze_text(text):
    result = classifier(text)
    return result[0]
from transformers import pipeline

# Load toxicity model once
toxicity_model = pipeline("text-classification", 
                          model="unitary/toxic-bert", 
                          tokenizer="unitary/toxic-bert")

def detect_toxicity(text: str):
    sentences = text.split(".")
    results = []
    for s in sentences:
        if s.strip():
            pred = toxicity_model(s[:512])  # truncate long text
            results.append({"sentence": s, "prediction": pred})
    return results
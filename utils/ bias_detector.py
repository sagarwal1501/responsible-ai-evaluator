import json

# Load gender-coded words (simple lexicon approach)
with open("data/gendered_words.json") as f:
    gendered_words = json.load(f)

def detect_bias(text: str):
    results = {"male_coded": [], "female_coded": []}
    for word in text.split():
        lw = word.lower().strip(",.!?")
        if lw in gendered_words["male"]:
            results["male_coded"].append(word)
        elif lw in gendered_words["female"]:
            results["female_coded"].append(word)
    return results
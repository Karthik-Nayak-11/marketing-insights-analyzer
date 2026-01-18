from utils.preprocess import clean_text

POSITIVE_WORDS = ["good", "great", "love", "excellent", "amazing"]
NEGATIVE_WORDS = ["bad", "slow", "expensive", "crash", "hate"]

THEMES = {
    "Pricing": ["price", "cost", "expensive"],
    "Support": ["support", "help", "response"],
    "Performance": ["slow", "crash", "bug"]
}

IMPROVEMENTS = {
    "Pricing": "Introduce flexible pricing plans",
    "Support": "Improve customer support response time",
    "Performance": "Fix stability and performance issues"
}

def analyze_feedback(text):
    text = clean_text(text)

    sentiment_score = 0
    for word in POSITIVE_WORDS:
        if word in text:
            sentiment_score += 1
    for word in NEGATIVE_WORDS:
        if word in text:
            sentiment_score -= 1

    sentiment = "Neutral"
    if sentiment_score > 0:
        sentiment = "Positive"
    elif sentiment_score < 0:
        sentiment = "Negative"

    detected_themes = []
    complaints = []
    suggestions = []

    for theme, keywords in THEMES.items():
        for kw in keywords:
            if kw in text:
                detected_themes.append(theme)
                complaints.append(f"Issue related to {theme}")
                suggestions.append(IMPROVEMENTS[theme])
                break

    return {
        "sentiment": sentiment,
        "themes": list(set(detected_themes)),
        "complaints": list(set(complaints)),
        "improvement_suggestions": list(set(suggestions))
    }

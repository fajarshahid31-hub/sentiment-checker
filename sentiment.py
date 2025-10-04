from textblob import TextBlob

def analyze(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0.1:
        label = "Positive"
    elif polarity < -0.1:
        label = "Negative"
    else:
        label = "Neutral"

    return label, polarity, subjectivity

if __name__ == "__main__":
    print("=== Simple Sentiment Checker ===")
    print("Type 'quit' to exit.\n")

    while True:
        text = input("Enter text: ").strip()
        if text.lower() in {"quit", "exit"}:
            print("Goodbye 👋")
            break

        label, polarity, subjectivity = analyze(text)
        print(f"\nResult: {label}")
        print(f"Polarity: {polarity:.3f} (−1 = negative → +1 = positive)")
        print(f"Subjectivity: {subjectivity:.3f} (0 = objective → 1 = subjective)\n")

from flask import Flask, request, render_template_string
from textblob import TextBlob

app = Flask(__name__)

# Simple HTML template
TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Sentiment Checker</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        textarea { width: 400px; height: 100px; }
        .positive { color: green; font-weight: bold; }
        .negative { color: red; font-weight: bold; }
        .neutral { color: gray; font-weight: bold; }
    </style>
</head>
<body>
    <h2>Simple Sentiment Checker</h2>
    <form method="POST">
        <textarea name="text" placeholder="Type something here...">{{ request.form.text or '' }}</textarea><br><br>
        <button type="submit">Analyze</button>
    </form>

    {% if result %}
        <h3>Result:</h3>
        <p class="{{ result.label|lower }}">
            Label: {{ result.label }}<br>
            Polarity: {{ result.polarity }}<br>
            Subjectivity: {{ result.subjectivity }}
        </p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form.get("text", "")
        blob = TextBlob(text)
        polarity = round(blob.sentiment.polarity, 3)
        subjectivity = round(blob.sentiment.subjectivity, 3)

        if polarity > 0.1:
            label = "Positive"
        elif polarity < -0.1:
            label = "Negative"
        else:
            label = "Neutral"

        result = {"label": label, "polarity": polarity, "subjectivity": subjectivity}
    return render_template_string(TEMPLATE, result=result, request=request)

if __name__ == "__main__":
    app.run(debug=True)

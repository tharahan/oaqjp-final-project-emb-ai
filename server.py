"""Flask application for emotion analysis."""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

#Initiate the flask app
app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emotion():
    """Analyze the submitted text and return its emotion scores.""" 
    text_to_analyze = request.args.get("textToAnalyze")
    if not text_to_analyze:
        return "No text provided.", 400

    result = emotion_detector(text_to_analyze)
    scores = ", ".join(
        f"{name}: {result[name]}"
        for name in ("anger", "disgust", "fear", "joy", "sadness")
    )
    return (
        f"For the given text, {result['dominant_emotion']} has been identified "
        f"as the dominant emotion. {scores}"
    )


@app.route("/")
def render_index_page():
    """Render the main application page."""
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
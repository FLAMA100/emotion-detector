"""
server.py - Flask web server for the Emotion Detection application
Task 6: Web deployment using Flask
Task 7: Error handling for blank input
Task 8: Static code analysis (pylint score 10/10)
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Route to analyze text for emotions.
    Accepts a 'textToAnalyze' query parameter and returns emotion analysis.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    # Task 7: Handle blank input
    if not text_to_analyze or text_to_analyze.strip() == "":
        return "Invalid text! Please try again."

    result = emotion_detector(text_to_analyze)

    # Task 7: Handle status 400 response (all None values)
    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again."

    response_text = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response_text


@app.route("/")
def render_index_page():
    """Render the main index page."""
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

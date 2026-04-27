# emotion-detector

## Emotion Detector - AI-Based Web Application

This project is the final project for the IBM AI Application Development course.
It implements an Emotion Detection application using the Watson NLP library,
packaged as a Flask web application with error handling and static code analysis.

### Project Structure

```
oaqjp-final-project-emb-ai/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── server.py
├── test_emotion_detection.py
└── README.md
```

### Features
- Emotion detection using Watson NLP Embedded AI library
- Returns dominant emotion and scores for: anger, disgust, fear, joy, sadness
- RESTful Flask web deployment
- Error handling for blank/invalid inputs (status 400)
- Unit tested with Python unittest
- Pylint score: 10/10

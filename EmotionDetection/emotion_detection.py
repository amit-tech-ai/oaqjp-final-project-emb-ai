"""Detect emotions in text using the Watson NLP library."""
import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return the emotion scores and the dominant emotion for the given text.

    All values are None if the service rejects the text with status code 400.
    """
    input_json = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(URL, headers=HEADERS, json=input_json, timeout=10)

    if response.status_code == 400:
        return dict.fromkeys(EMOTIONS + ("dominant_emotion",))
    response.raise_for_status()

    scores = response.json()["emotionPredictions"][0]["emotion"]
    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result["dominant_emotion"] = max(EMOTIONS, key=result.get)
    return result

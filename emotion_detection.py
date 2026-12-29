# import requests
# text_to_analyze = "I am feeling happy today!"
# def emotion_detector(text):
    
#     url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
#     headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
#     input_json = { "raw_document": { "text": text } }
#     response = requests.post(url, headers=headers, json=input_json)
#     return response.json()

# # Example usage
# result = emotion_detector(text_to_analyze)
# print(result)

import requests

def emotion_detector(text):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    input_json = {"raw_document": {"text": text}}
    response = requests.post(url, headers=headers, json=input_json, timeout=10)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    try:
        print(emotion_detector("I am feeling happy today!"))
    except requests.exceptions.RequestException as e:
        print(f"Could not reach the emotion service: {e}")

import requests
import json

def emotion_detection(text_to_analyze):
    # Define the URL for the emotion detection API
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Create the payload with the text to be analyzed
    myobj = { "raw_document": { "text": text_to_analyze } }

    # Set the headers with the required model ID for the API
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Make a POST request to the API with the payload and headers
    response = requests.post(url, json=myobj, headers=header)

    # Check if the request was successful
    if response.status_code == 200:
        # Parse the response as JSON
        formatted_response = json.loads(response.text)
        
        # Extract the emotions from the response
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        
        # Determine the dominant emotion
        dominant_emotion = max(emotions, key=emotions.get) if emotions else None
        
        # Return the emotions and dominant emotion
        return {
            'anger': emotions.get('anger'),
            'disgust': emotions.get('disgust'),
            'fear': emotions.get('fear'),
            'joy': emotions.get('joy'),
            'sadness': emotions.get('sadness'),
            'dominant_emotion': dominant_emotion
        }
    elif response.status_code == 400:
        # Return None values if the request was not successful
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }


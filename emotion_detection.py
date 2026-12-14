"""Module de détection d'émotions via Watson NLP EmotionPredict."""
import requests


def emotion_detector(text_to_analyze):
    """Détecte les émotions d'un texte via Watson NLP EmotionPredict.

    Args:
        text_to_analyze (str): Le texte à analyser.

    Returns:
        str: La réponse brute de l'API (JSON sous forme de texte).
    """
    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id":
            "emotion_aggregated-workflow_lang_en_stock"
    }
    myobj = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=myobj, headers=headers, timeout=30)
    return response.text

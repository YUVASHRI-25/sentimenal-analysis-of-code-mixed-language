"""
Utility functions for text preprocessing and language detection
"""

import re
from typing import List, Dict
import unicodedata


def preprocess_text(text: str) -> str:
    """
    Preprocess code-mixed text for sentiment analysis
    
    Args:
        text: Raw input text
    
    Returns:
        Preprocessed text
    """
    if not text:
        return ""
    
    # Normalize unicode characters
    text = unicodedata.normalize('NFKC', text)
    
    # Convert to lowercase
    text = text.lower()
    
    # Handle common social media patterns
    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Remove mentions (@username)
    text = re.sub(r'@\w+', '', text)
    
    # Remove hashtag symbol but keep the text
    text = re.sub(r'#(\w+)', r'\1', text)
    
    # Normalize repeated characters (e.g., "gooood" -> "good")
    text = re.sub(r'(.)\1{2,}', r'\1\1', text)
    
    # Handle common transliteration variations
    text = normalize_transliterations(text)
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    return text.strip()


def normalize_transliterations(text: str) -> str:
    """
    Normalize common transliteration variations in code-mixed text
    """
    # Common Hindi transliteration normalizations
    replacements = {
        'kya': 'kya',
        'kyaa': 'kya',
        'hai': 'hai',
        'hain': 'hai',
        'he': 'hai',
        'mein': 'mein',
        'main': 'main',
        'nahi': 'nahi',
        'nahin': 'nahi',
        'nhi': 'nahi',
        'acha': 'accha',
        'achchha': 'accha',
        'bahut': 'bahut',
        'bohot': 'bahut',
        'boht': 'bahut',
    }
    
    words = text.split()
    normalized_words = [replacements.get(word, word) for word in words]
    return ' '.join(normalized_words)


def detect_language_mix(text: str) -> List[str]:
    """
    Detect which languages are mixed in the text
    
    Args:
        text: Input text
    
    Returns:
        List of detected language codes
    """
    detected = []
    
    # Check for Devanagari script (Hindi)
    if re.search(r'[\u0900-\u097F]', text):
        detected.append('hi')
    
    # Check for Bengali script
    if re.search(r'[\u0980-\u09FF]', text):
        detected.append('bn')
    
    # Check for Tamil script
    if re.search(r'[\u0B80-\u0BFF]', text):
        detected.append('ta')
    
    # Check for Telugu script
    if re.search(r'[\u0C00-\u0C7F]', text):
        detected.append('te')
    
    # Check for Arabic script (Urdu)
    if re.search(r'[\u0600-\u06FF]', text):
        detected.append('ur')
    
    # Check for Latin script (English/Spanish/etc.)
    if re.search(r'[a-zA-Z]', text):
        # Further distinguish between English and Spanish
        spanish_indicators = ['ñ', 'á', 'é', 'í', 'ó', 'ú', 'ü']
        if any(char in text.lower() for char in spanish_indicators):
            detected.append('es')
        detected.append('en')
    
    # Check for romanized Hindi words
    hindi_romanized_words = [
        'kya', 'hai', 'mein', 'nahi', 'accha', 'bahut', 'yaar', 'bhai',
        'aur', 'toh', 'bhi', 'ka', 'ki', 'ko', 'se', 'par', 'pe',
        'tha', 'thi', 'the', 'hoga', 'hogi', 'kaise', 'kaisa', 'kaisi',
        'abhi', 'sab', 'kuch', 'zyada', 'kam', 'paas', 'dur', 'yahan'
    ]
    
    text_lower = text.lower()
    if any(word in text_lower.split() for word in hindi_romanized_words):
        if 'hi' not in detected:
            detected.append('hi-romanized')
    
    # If no script detected, assume English
    if not detected:
        detected.append('en')
    
    return detected


def get_language_pair(detected_languages: List[str]) -> str:
    """
    Determine the language pair from detected languages
    
    Args:
        detected_languages: List of detected language codes
    
    Returns:
        Language pair code (e.g., 'hi-en')
    """
    if 'hi' in detected_languages or 'hi-romanized' in detected_languages:
        if 'en' in detected_languages:
            return 'hi-en'
    if 'es' in detected_languages and 'en' in detected_languages:
        return 'es-en'
    if 'bn' in detected_languages and 'en' in detected_languages:
        return 'bn-en'
    if 'ta' in detected_languages and 'en' in detected_languages:
        return 'ta-en'
    if 'te' in detected_languages and 'en' in detected_languages:
        return 'te-en'
    
    return 'en'


def split_sentences(text: str) -> List[str]:
    """
    Split text into sentences, handling code-mixed punctuation
    
    Args:
        text: Input text
    
    Returns:
        List of sentences
    """
    # Handle common sentence endings
    # Including Devanagari danda (।)
    sentences = re.split(r'[.!?।]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences


def extract_entities(text: str) -> Dict[str, List[str]]:
    """
    Extract named entities from code-mixed text
    
    Args:
        text: Input text
    
    Returns:
        Dictionary of entity types and their values
    """
    entities = {
        "mentions": [],
        "hashtags": [],
        "urls": [],
        "emojis": []
    }
    
    # Extract mentions
    entities["mentions"] = re.findall(r'@(\w+)', text)
    
    # Extract hashtags
    entities["hashtags"] = re.findall(r'#(\w+)', text)
    
    # Extract URLs
    entities["urls"] = re.findall(r'https?://\S+|www\.\S+', text)
    
    # Extract emojis
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F1E0-\U0001F1FF"  # flags
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "]+",
        flags=re.UNICODE
    )
    entities["emojis"] = emoji_pattern.findall(text)
    
    return entities

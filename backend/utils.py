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
    Supports 10 major Indian languages + Spanish
    
    Args:
        text: Input text
    
    Returns:
        List of detected language codes
    """
    detected = []
    text_lower = text.lower()
    words = text_lower.split()
    
    # === Script-based Detection (Native Scripts) ===
    
    # Check for Devanagari script (Hindi, Marathi)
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
    
    # Check for Kannada script
    if re.search(r'[\u0C80-\u0CFF]', text):
        detected.append('kn')
    
    # Check for Malayalam script
    if re.search(r'[\u0D00-\u0D7F]', text):
        detected.append('ml')
    
    # Check for Gujarati script
    if re.search(r'[\u0A80-\u0AFF]', text):
        detected.append('gu')
    
    # Check for Gurmukhi script (Punjabi)
    if re.search(r'[\u0A00-\u0A7F]', text):
        detected.append('pa')
    
    # Check for Arabic script (Urdu)
    if re.search(r'[\u0600-\u06FF]', text):
        detected.append('ur')
    
    # === Romanized Language Detection ===
    
    # Hindi/Hinglish romanized words
    hindi_words = {
        'kya', 'hai', 'mein', 'nahi', 'accha', 'bahut', 'yaar', 'bhai',
        'aur', 'toh', 'bhi', 'ka', 'ki', 'ko', 'se', 'par', 'pe',
        'tha', 'thi', 'the', 'hoga', 'hogi', 'kaise', 'kaisa', 'kaisi',
        'abhi', 'sab', 'kuch', 'zyada', 'kam', 'paas', 'dur', 'yahan',
        'woh', 'yeh', 'hum', 'tum', 'aap', 'karo', 'karna', 'raha',
        'rahi', 'rahe', 'hona', 'jana', 'aana', 'lena', 'dena', 'dekho',
        'suno', 'bolo', 'chalo', 'theek', 'sahi', 'galat', 'pyaar', 'dost'
    }
    
    # Tamil/Tanglish romanized words
    tamil_words = {
        'enna', 'epdi', 'eruka', 'iruku', 'irukku', 'nalla', 'illa', 'illai',
        'romba', 'semma', 'theri', 'mass', 'vera', 'level', 'super', 'poda',
        'podi', 'vanakkam', 'nandri', 'ama', 'aama', 'seri', 'paravala',
        'soldra', 'sollra', 'pannra', 'pannunga', 'vaanga', 'ponga', 'inga',
        'anga', 'enga', 'yenna', 'yepdi', 'ethuku', 'yen', 'enaku', 'unaku',
        'azhaga', 'arumai', 'kashtam', 'sogam', 'sandhosham', 'kovam', 'bayam',
        'da', 'di', 'pa', 'ma', 'thala', 'machan', 'macha', 'nanba', 'thambi'
    }
    
    # Telugu romanized words
    telugu_words = {
        'enti', 'ela', 'undi', 'undi', 'manchidi', 'baaga', 'chala', 'ledu',
        'kaadu', 'avunu', 'kadu', 'raa', 'ra', 'vastunna', 'vellipotunna',
        'emundi', 'enduku', 'ekkada', 'ikkada', 'akkada', 'evaru', 'nenu',
        'nuvvu', 'meeru', 'vaadu', 'aamey', 'manam', 'bagundi', 'bavundi',
        'super', 'mass', 'dora', 'anna', 'akka', 'bava', 'bammardi'
    }
    
    # Bengali/Benglish romanized words
    bengali_words = {
        'ki', 'kemon', 'achen', 'acho', 'bhalo', 'kharap', 'hobe', 'korbo',
        'jabo', 'asbo', 'khabo', 'dekhbo', 'sunbo', 'bolbo', 'ami', 'tumi',
        'apni', 'se', 'ora', 'amra', 'tomra', 'apnara', 'ekhane', 'okhane',
        'kothay', 'keno', 'kobe', 'darun', 'sundor', 'mishti', 'didi', 'dada',
        'bhai', 'bon', 'maa', 'baba', 'thik', 'ache', 'nei', 'hoye', 'gelo'
    }
    
    # Marathi romanized words
    marathi_words = {
        'kay', 'kasa', 'aahe', 'nahi', 'chhan', 'khup', 'mast', 'bhau',
        'tai', 'dada', 'aai', 'baba', 'mi', 'tu', 'tumhi', 'apan', 'amhi',
        'karto', 'karte', 'jato', 'jate', 'yeto', 'yete', 'kha', 'pee',
        'baghto', 'aikto', 'bola', 'zala', 'hota', 'asel', 'nako', 'pahije',
        'bara', 'wait', 'sundar', 'changla', 'ekdum', 'kadhi', 'kuthe', 'koni'
    }
    
    # Kannada romanized words
    kannada_words = {
        'enu', 'hege', 'ide', 'illa', 'chennagi', 'tumba', 'thumba', 'banni',
        'hogi', 'baa', 'anna', 'akka', 'avva', 'appa', 'naanu', 'neenu',
        'neevu', 'avanu', 'avalu', 'adu', 'idu', 'yelli', 'illi', 'alli',
        'yaake', 'yaaru', 'hegiddiya', 'madtini', 'bartini', 'hogtini',
        'super', 'mass', 'guru', 'maga', 'machi', 'sakkath', 'haude', 'solpa'
    }
    
    # Malayalam romanized words
    malayalam_words = {
        'enthu', 'engane', 'und', 'illa', 'nalla', 'valare', 'kollam', 'pore',
        'vaa', 'po', 'chechi', 'chetta', 'amma', 'achan', 'njan', 'nee',
        'ningal', 'avan', 'aval', 'avar', 'evide', 'ivide', 'avide', 'enthinaa',
        'aaru', 'sugham', 'mathi', 'venda', 'venam', 'potte', 'mone', 'mole',
        'adipoli', 'kidilan', 'mass', 'pwoli', 'machane', 'kidu', 'katta'
    }
    
    # Gujarati romanized words
    gujarati_words = {
        'shu', 'kem', 'chhe', 'nathi', 'saaru', 'bahu', 'majama', 'bhai',
        'ben', 'mummy', 'papa', 'hu', 'tu', 'tame', 'ae', 'pelu', 'aavjo',
        'kem cho', 'maja', 'aavu', 'jaavu', 'khaavu', 'karvu', 'bolvu',
        'kya', 'ahiya', 'tyaa', 'kem', 'kon', 'kai', 'chokri', 'chokro',
        'farak', 'fayde', 'sachi', 'khotu', 'thik', 'barobar', 'mast'
    }
    
    # Punjabi romanized words
    punjabi_words = {
        'ki', 'kiven', 'hai', 'nahi', 'vadiya', 'bahut', 'sohna', 'veer',
        'bhaji', 'paji', 'paaji', 'bebe', 'baapu', 'main', 'tusi', 'tussi',
        'assi', 'ohh', 'ehh', 'kithe', 'ethe', 'othe', 'kyu', 'kaun', 'kehra',
        'changa', 'mada', 'panga', 'chakk', 'chak', 'oye', 'yaar', 'veere',
        'kiddan', 'sahi', 'galat', 'patola', 'gabru', 'jatt', 'putt', 'kudiye'
    }
    
    # Spanish romanized words
    spanish_words = {
        'hola', 'como', 'estas', 'bien', 'mal', 'gracias', 'por', 'favor',
        'que', 'bueno', 'malo', 'si', 'muy', 'mucho', 'poco', 'grande',
        'pequeno', 'bonito', 'feo', 'amor', 'odio', 'feliz', 'triste',
        'amigo', 'familia', 'casa', 'trabajo', 'escuela', 'comida', 'agua',
        'tiempo', 'dinero', 'vida', 'muerte', 'noche', 'dia', 'mañana',
        'chico', 'chica', 'hombre', 'mujer', 'nino', 'nina', 'padre', 'madre'
    }
    
    # Check for romanized words
    word_set = set(words)
    
    if word_set & hindi_words and 'hi' not in detected:
        detected.append('hi-romanized')
    if word_set & tamil_words and 'ta' not in detected:
        detected.append('ta-romanized')
    if word_set & telugu_words and 'te' not in detected:
        detected.append('te-romanized')
    if word_set & bengali_words and 'bn' not in detected:
        detected.append('bn-romanized')
    if word_set & marathi_words and 'mr' not in detected:
        detected.append('mr-romanized')
    if word_set & kannada_words and 'kn' not in detected:
        detected.append('kn-romanized')
    if word_set & malayalam_words and 'ml' not in detected:
        detected.append('ml-romanized')
    if word_set & gujarati_words and 'gu' not in detected:
        detected.append('gu-romanized')
    if word_set & punjabi_words and 'pa' not in detected:
        detected.append('pa-romanized')
    if word_set & spanish_words:
        detected.append('es')
    
    # Check for Latin script (English)
    if re.search(r'[a-zA-Z]', text):
        # Check for Spanish special characters
        spanish_indicators = ['ñ', 'á', 'é', 'í', 'ó', 'ú', 'ü', '¿', '¡']
        if any(char in text.lower() for char in spanish_indicators):
            if 'es' not in detected:
                detected.append('es')
        if 'en' not in detected:
            detected.append('en')
    
    # If no language detected, assume English
    if not detected:
        detected.append('en')
    
    return detected


def get_language_pair(detected_languages: List[str]) -> str:
    """
    Determine the language pair from detected languages
    Supports 10 major language pairs
    
    Args:
        detected_languages: List of detected language codes
    
    Returns:
        Language pair code (e.g., 'hi-en')
    """
    # Check for each language pair
    lang_mappings = {
        ('hi', 'hi-romanized'): 'hi-en',      # Hindi-English
        ('ta', 'ta-romanized'): 'ta-en',      # Tamil-English
        ('te', 'te-romanized'): 'te-en',      # Telugu-English
        ('bn', 'bn-romanized'): 'bn-en',      # Bengali-English
        ('mr', 'mr-romanized'): 'mr-en',      # Marathi-English
        ('kn', 'kn-romanized'): 'kn-en',      # Kannada-English
        ('ml', 'ml-romanized'): 'ml-en',      # Malayalam-English
        ('gu', 'gu-romanized'): 'gu-en',      # Gujarati-English
        ('pa', 'pa-romanized'): 'pa-en',      # Punjabi-English
        ('es',): 'es-en',                      # Spanish-English
    }
    
    has_english = 'en' in detected_languages
    
    for lang_codes, pair in lang_mappings.items():
        for code in lang_codes:
            if code in detected_languages:
                if has_english or code.endswith('-romanized'):
                    return pair
    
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

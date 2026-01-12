"""
Sentiment Analyzer for Code-Mixed Languages
Uses transformer-based models for multilingual sentiment analysis
"""

import re
from typing import Dict, Optional
import numpy as np


# Emoji sentiment mappings
POSITIVE_EMOJIS = set([
    '😀', '😃', '😄', '😁', '😊', '😇', '🙂', '😉', '😌', '😍', '🥰', '😘', '😗',
    '😙', '😚', '🤗', '🤩', '🥳', '😎', '🤓', '😏', '💪', '👍', '👏', '🙌', '🤝',
    '❤️', '💕', '💖', '💗', '💓', '💘', '💝', '🧡', '💛', '💚', '💙', '💜', '🖤',
    '🔥', '⭐', '🌟', '✨', '💯', '🎉', '🎊', '🏆', '🥇', '✅', '☑️', '👌', '🤟',
    '✌️', '🤘', '🙏', '💐', '🌹', '🌸', '🌺', '🌻', '🌼', '😸', '😺', '😻', '💫'
])

NEGATIVE_EMOJIS = set([
    '😞', '😔', '😟', '😕', '🙁', '☹️', '😣', '😖', '😫', '😩', '🥺', '😢', '😭',
    '😤', '😠', '😡', '🤬', '😈', '👿', '💀', '☠️', '💩', '🤡', '👎', '👊', '🖕',
    '😰', '😨', '😱', '😳', '🤯', '😬', '😵', '🤢', '🤮', '🤧', '😷', '🤒', '🤕',
    '💔', '❌', '⛔', '🚫', '❎', '😿', '😾', '🙀', '😹', '💢', '😓', '😥', '😪'
])


class SentimentAnalyzer:
    """
    Sentiment analyzer for code-mixed languages
    Supports Hinglish, Spanglish, and other language mixtures
    """
    
    def __init__(self, model_name: str = "xlm-roberta-base"):
        """
        Initialize the sentiment analyzer
        
        Args:
            model_name: Name of the transformer model to use
        """
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.is_loaded = False
        self._load_model()
    
    def _load_model(self):
        """Load the sentiment analysis model"""
        try:
            from transformers import AutoTokenizer, AutoModelForSequenceClassification
            import torch
            
            # Using a multilingual model that works well with code-mixed text
            # You can replace with a fine-tuned model for better results
            model_name = "cardiffnlp/twitter-xlm-roberta-base-sentiment"
            
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
            self.model.eval()
            self.is_loaded = True
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            self.model.to(self.device)
            print(f"Model loaded successfully on {self.device}")
        except Exception as e:
            print(f"Warning: Could not load transformer model: {e}")
            print("Falling back to rule-based sentiment analysis")
            self.is_loaded = False
    
    def _rule_based_analysis(self, text: str) -> Dict:
        """
        Fallback rule-based sentiment analysis for code-mixed text
        """
        # Positive words in English, Hindi (Romanized), Tamil (Romanized), Spanish
        positive_words = [
            # English - common positive words
            'good', 'great', 'awesome', 'amazing', 'excellent', 'love', 'happy',
            'wonderful', 'fantastic', 'best', 'nice', 'perfect', 'beautiful',
            'lovely', 'brilliant', 'superb', 'outstanding', 'incredible', 'cool',
            'fine', 'well', 'better', 'like', 'enjoy', 'fun', 'glad', 'pleased',
            'delighted', 'thrilled', 'excited', 'positive', 'thanks', 'thank',
            'appreciated', 'helpful', 'friendly', 'kind', 'sweet', 'cute',
            # Hindi (Romanized) - common positive words  
            'accha', 'achha', 'acha', 'badhiya', 'mast', 'zabardast', 'shandar',
            'pyar', 'khushi', 'maja', 'badiya', 'sundar', 'sahi', 'theek',
            'kamaal', 'jabardast', 'shaandaar', 'behtareen', 'lajawab', 'gazab',
            'dhamaal', 'jhakkas', 'bindaas', 'kadak', 'fatafat', 'khubsurat',
            'pasand', 'prem', 'anand', 'prasanna', 'uttam', 'shreshtha',
            # Tamil (Romanized) - common positive words
            'nalla', 'nallaa', 'super', 'semma', 'theri', 'mass', 'vera',
            'level', 'romba', 'nandraga', 'arumai', 'azhaaga', 'inippu',
            'sugam', 'magizhchi', 'sandhosham', 'mikka', 'periya', 'paravala',
            'ok', 'okay', 'seri', 'nallavanga', 'nandri',
            # Telugu (Romanized)
            'manchidi', 'baaga', 'chala', 'super', 'bagundi', 'bavundi',
            # Bengali (Romanized)
            'bhalo', 'darun', 'khub', 'sundor', 'besh',
            # Spanish
            'bueno', 'excelente', 'amor', 'feliz', 'maravilloso', 'increible',
            'genial', 'fantastico', 'mejor', 'bonito', 'perfecto', 'bien',
            'gracias', 'lindo', 'hermoso', 'encanta', 'alegre'
        ]
        
        # Negative words in English, Hindi (Romanized), Tamil (Romanized), Spanish
        negative_words = [
            # English - common negative words
            'bad', 'terrible', 'awful', 'horrible', 'hate', 'sad', 'worst',
            'poor', 'disappointing', 'angry', 'upset', 'boring', 'ugly',
            'wrong', 'fail', 'failed', 'failure', 'useless', 'waste', 'stupid',
            'dumb', 'pathetic', 'disgusting', 'annoying', 'frustrated', 'mad',
            'irritating', 'annoyed', 'disappointed', 'unhappy', 'miserable',
            'sucks', 'suck', 'crap', 'rubbish', 'trash', 'garbage', 'sick',
            'tired', 'painful', 'hurt', 'broken', 'worse', 'problem', 'issue',
            # Hindi (Romanized) - common negative words
            'bura', 'kharab', 'ganda', 'bekaar', 'bekar', 'ghatiya', 'nafrat',
            'dukh', 'gussa', 'pareshaan', 'wahiyat', 'bakwas', 'faltu', 'bakwaas',
            'galat', 'buri', 'nikamma', 'kamina', 'bewakoof', 'pagal', 'chutiya',
            'harami', 'gadha', 'ullu', 'bevakuf', 'naalayak', 'nikammi', 'fazul',
            'beizzat', 'sharam', 'problem', 'mushkil', 'takleef', 'dard',
            # Tamil (Romanized) - common negative words
            'mosam', 'ketta', 'kettavan', 'sandai', 'kovam', 'sogam', 'kashtam',
            'mokka', 'waste', 'worthless', 'pei', 'veri', 'aambalai', 'okkali',
            'porandavan', 'naye', 'paavi', 'poda', 'podi', 'poi', 'thappu',
            # Telugu (Romanized)
            'cheddadi', 'kastam', 'mosam', 'pedda',
            # Bengali (Romanized)
            'kharap', 'baje', 'manda', 'dosh',
            # Spanish
            'malo', 'terrible', 'horrible', 'odio', 'triste', 'peor',
            'decepcionante', 'feo', 'aburrido', 'enojado', 'enfermo', 'dolor'
        ]
        
        # Intensifiers that boost sentiment
        intensifiers = [
            'very', 'really', 'so', 'too', 'extremely', 'absolutely', 'totally',
            'completely', 'highly', 'deeply', 'truly', 'seriously',
            'bahut', 'bohot', 'boht', 'itna', 'kitna', 'zyada', 'ekdam', 'bilkul',
            'romba', 'mikka', 'chala', 'khub', 'muy', 'mucho', 'demasiado'
        ]
        
        # Negation words that flip sentiment
        negations = [
            'not', 'no', 'never', 'neither', 'nobody', 'nothing', 'nowhere',
            'hardly', 'barely', 'dont', "don't", 'doesnt', "doesn't", 'didnt',
            "didn't", 'wont', "won't", 'cant', "can't", 'cannot', 'isnt', "isn't",
            'nahi', 'nhi', 'nahin', 'mat', 'na', 'mana', 'kabhi',
            'illa', 'illai', 'vendam', 'koodathu',
            'ledu', 'kaadu', 'no', 'nunca', 'nada', 'nadie'
        ]
        
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        
        pos_count = 0
        neg_count = 0
        has_intensifier = False
        has_negation = False
        
        # Count emoji sentiment
        for char in text:
            if char in POSITIVE_EMOJIS:
                pos_count += 1.5  # Emojis have strong impact
            elif char in NEGATIVE_EMOJIS:
                neg_count += 1.5
        
        # Check for intensifiers and negations
        for word in words:
            if word in intensifiers:
                has_intensifier = True
            if word in negations:
                has_negation = True
        
        # Count positive and negative words
        for i, word in enumerate(words):
            # Check if preceded by negation (within 3 words)
            is_negated = False
            for j in range(max(0, i-3), i):
                if words[j] in negations:
                    is_negated = True
                    break
            
            if word in positive_words:
                if is_negated:
                    neg_count += 1  # Negated positive = negative
                else:
                    pos_count += 1
            elif word in negative_words:
                if is_negated:
                    pos_count += 0.5  # Negated negative = mild positive
                else:
                    neg_count += 1
        
        # Apply intensifier boost
        if has_intensifier:
            pos_count *= 1.3
            neg_count *= 1.3
        
        total = pos_count + neg_count
        
        if total == 0:
            return {
                "sentiment": "neutral",
                "confidence": 0.6,
                "scores": {"positive": 0.25, "negative": 0.25, "neutral": 0.50}
            }
        
        # Calculate scores
        pos_score = pos_count / (total + 0.5)
        neg_score = neg_count / (total + 0.5)
        neu_score = max(0, 1 - pos_score - neg_score)
        
        # Normalize scores
        total_score = pos_score + neg_score + neu_score
        pos_score /= total_score
        neg_score /= total_score
        neu_score /= total_score
        
        # Determine sentiment
        if pos_score > neg_score and pos_score > 0.35:
            sentiment = "positive"
            confidence = min(0.5 + pos_score * 0.5, 0.95)
        elif neg_score > pos_score and neg_score > 0.35:
            sentiment = "negative"
            confidence = min(0.5 + neg_score * 0.5, 0.95)
        else:
            sentiment = "neutral"
            confidence = min(0.5 + neu_score * 0.3, 0.85)
        
        return {
            "sentiment": sentiment,
            "confidence": round(confidence, 4),
            "scores": {
                "positive": round(pos_score, 4),
                "negative": round(neg_score, 4),
                "neutral": round(neu_score, 4)
            }
        }
    
    def analyze(self, text: str, language_pair: Optional[str] = "auto") -> Dict:
        """
        Analyze sentiment of code-mixed text
        
        Args:
            text: Input text (can be code-mixed)
            language_pair: Language pair code (e.g., 'hi-en' for Hinglish)
        
        Returns:
            Dictionary with sentiment, confidence, and scores
        """
        if not self.is_loaded:
            return self._rule_based_analysis(text)
        
        try:
            import torch
            
            # Tokenize input
            inputs = self.tokenizer(
                text, 
                return_tensors="pt", 
                truncation=True, 
                max_length=512,
                padding=True
            )
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Get prediction
            with torch.no_grad():
                outputs = self.model(**inputs)
                probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
                probs = probs.cpu().numpy()[0]
            
            # Map to sentiment labels (model specific)
            labels = ["negative", "neutral", "positive"]
            scores = {label: float(prob) for label, prob in zip(labels, probs)}
            
            # Get predicted sentiment
            predicted_idx = np.argmax(probs)
            sentiment = labels[predicted_idx]
            confidence = float(probs[predicted_idx])
            
            return {
                "sentiment": sentiment,
                "confidence": round(confidence, 4),
                "scores": {k: round(v, 4) for k, v in scores.items()}
            }
            
        except Exception as e:
            print(f"Model inference error: {e}")
            return self._rule_based_analysis(text)


# Singleton instance for reuse
_analyzer_instance = None

def get_analyzer() -> SentimentAnalyzer:
    """Get or create singleton analyzer instance"""
    global _analyzer_instance
    if _analyzer_instance is None:
        _analyzer_instance = SentimentAnalyzer()
    return _analyzer_instance

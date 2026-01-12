"""
Sentiment Analyzer for Code-Mixed Languages
Uses transformer-based models for multilingual sentiment analysis
"""

import os
import re
from typing import Dict, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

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
    
    def __init__(self, model_name: str = None):
        """
        Initialize the sentiment analyzer
        
        Args:
            model_name: Name of the transformer model to use
        """
        # Get model name from environment or use default
        self.model_name = model_name or os.getenv(
            'MODEL_NAME', 
            'cardiffnlp/twitter-xlm-roberta-base-sentiment'
        )
        self.use_transformer = os.getenv('USE_TRANSFORMER_MODEL', 'False').lower() == 'true'
        self.model = None
        self.tokenizer = None
        self.is_loaded = False
        self.device = None
        
        if self.use_transformer:
            self._load_model()
        else:
            print("Using rule-based sentiment analysis (USE_TRANSFORMER_MODEL=False)")
    
    def _load_model(self):
        """Load the sentiment analysis model"""
        try:
            from transformers import AutoTokenizer, AutoModelForSequenceClassification
            import torch
            
            print(f"Loading model: {self.model_name}")
            
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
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
        Supports 10 major languages: Hindi, Tamil, Telugu, Bengali, Marathi,
        Kannada, Malayalam, Gujarati, Punjabi, Spanish + English
        """
        # Positive words across all 10 languages
        positive_words = {
            # English - common positive words
            'good', 'great', 'awesome', 'amazing', 'excellent', 'love', 'happy',
            'wonderful', 'fantastic', 'best', 'nice', 'perfect', 'beautiful',
            'lovely', 'brilliant', 'superb', 'outstanding', 'incredible', 'cool',
            'fine', 'well', 'better', 'like', 'enjoy', 'fun', 'glad', 'pleased',
            'delighted', 'thrilled', 'excited', 'positive', 'thanks', 'thank',
            'appreciated', 'helpful', 'friendly', 'kind', 'sweet', 'cute',
            
            # Hindi (Romanized)
            'accha', 'achha', 'acha', 'badhiya', 'mast', 'zabardast', 'shandar',
            'pyar', 'khushi', 'maja', 'badiya', 'sundar', 'sahi', 'theek',
            'kamaal', 'jabardast', 'shaandaar', 'behtareen', 'lajawab', 'gazab',
            'dhamaal', 'jhakkas', 'bindaas', 'kadak', 'fatafat', 'khubsurat',
            'pasand', 'prem', 'anand', 'prasanna', 'uttam', 'shreshtha',
            
            # Tamil (Romanized)
            'nalla', 'nallaa', 'super', 'semma', 'theri', 'mass', 'vera',
            'level', 'nandraga', 'arumai', 'azhaaga', 'inippu', 'kidilan',
            'sugam', 'magizhchi', 'sandhosham', 'periya', 'paravala',
            'seri', 'nallavanga', 'nandri', 'adipoli', 'kidu', 'thala',
            
            # Telugu (Romanized)
            'manchidi', 'baaga', 'chala', 'bagundi', 'bavundi', 'superb',
            'masthu', 'baagundhee', 'prema', 'santosham', 'anandham',
            
            # Bengali (Romanized)
            'bhalo', 'darun', 'khub', 'sundor', 'besh', 'valo', 'shundor',
            'khushi', 'ananda', 'shanti', 'mishti', 'sundar', 'cha',
            
            # Marathi (Romanized)
            'chhan', 'mast', 'khup', 'sundar', 'changla', 'barobar',
            'majha', 'aawadla', 'khush', 'anand', 'premcha', 'uttam',
            
            # Kannada (Romanized)
            'chennagi', 'tumba', 'thumba', 'sakkath', 'haude', 'olledu',
            'khushi', 'santhosha', 'sundara', 'preethi', 'sogasu',
            
            # Malayalam (Romanized)
            'nalla', 'valare', 'kollam', 'adipoli', 'kidilan', 'pwoli',
            'kidu', 'katta', 'sugham', 'santhosham', 'ishtam', 'nannayi',
            
            # Gujarati (Romanized)
            'saaru', 'bahu', 'majama', 'saru', 'sundar', 'rangeen',
            'khush', 'anand', 'maja', 'mast', 'fatafat', 'sachi',
            
            # Punjabi (Romanized)
            'vadiya', 'bahut', 'sohna', 'changa', 'badhiya', 'shandar',
            'pyaar', 'khushi', 'mast', 'sahi', 'jabardast', 'kamaal',
            
            # Spanish
            'bueno', 'excelente', 'amor', 'feliz', 'maravilloso', 'increible',
            'genial', 'fantastico', 'mejor', 'bonito', 'perfecto', 'bien',
            'gracias', 'lindo', 'hermoso', 'encanta', 'alegre', 'contento'
        }
        
        # Negative words across all 10 languages
        negative_words = {
            # English - common negative words
            'bad', 'terrible', 'awful', 'horrible', 'hate', 'sad', 'worst',
            'poor', 'disappointing', 'angry', 'upset', 'boring', 'ugly',
            'wrong', 'fail', 'failed', 'failure', 'useless', 'waste', 'stupid',
            'dumb', 'pathetic', 'disgusting', 'annoying', 'frustrated', 'mad',
            'irritating', 'annoyed', 'disappointed', 'unhappy', 'miserable',
            'sucks', 'suck', 'crap', 'rubbish', 'trash', 'garbage', 'sick',
            'tired', 'painful', 'hurt', 'broken', 'worse', 'problem', 'issue',
            'slow', 'crash', 'crashes', 'crashed', 'crashing', 'lag', 'lagging',
            'laggy', 'buggy', 'bug', 'bugs', 'freeze', 'freezes', 'frozen',
            'hang', 'hangs', 'hanging', 'error', 'errors', 'glitch', 'glitchy',
            'unresponsive', 'unstable', 'unreliable', 'inconsistent', 'flawed',
            'defective', 'faulty', 'inferior', 'subpar', 'mediocre', 'lacking',
            'underwhelming', 'frustrating', 'aggravating', 'infuriating',
            'dissatisfied', 'regret', 'regretful', 'wasted', 'overrated',
            'overhyped', 'letdown', 'disaster', 'nightmare', 'mess', 'messy',
            'clunky', 'awkward', 'confusing', 'complicated', 'difficult',
            'impossible', 'unusable', 'impractical', 'inconvenient', 'annoying',
            
            # Hindi (Romanized)
            'bura', 'kharab', 'ganda', 'bekaar', 'bekar', 'ghatiya', 'nafrat',
            'slow', 'dhima', 'dheema', 'latency', 'hang', 'crash',
            'dukh', 'gussa', 'pareshaan', 'wahiyat', 'bakwas', 'faltu', 'bakwaas',
            'galat', 'buri', 'nikamma', 'bewakoof', 'pagal', 'naalayak',
            'fazul', 'mushkil', 'takleef', 'dard', 'problem',
            
            # Tamil (Romanized)
            'mosam', 'ketta', 'kettavan', 'sandai', 'kovam', 'sogam', 'kashtam',
            'mokka', 'waste', 'worthless', 'paavi', 'thappu', 'serila',
            'koothi', 'okkali', 'bayam', 'valikuthu', 'vedhanai',
            
            # Telugu (Romanized)
            'cheddadi', 'kastam', 'mosam', 'chedu', 'nashtam', 'dukkham',
            'kopam', 'baadhaga', 'peddha', 'tappuga', 'avasaram',
            
            # Bengali (Romanized)
            'kharap', 'baje', 'manda', 'dosh', 'koshto', 'dukkho',
            'raag', 'boka', 'pagol', 'gelo', 'bhul', 'shomossa',
            
            # Marathi (Romanized)
            'vaait', 'kharab', 'ganda', 'bekaar', 'wahiyat', 'dukh',
            'raag', 'tras', 'samasya', 'chuk', 'galat', 'nirash',
            
            # Kannada (Romanized)
            'ketta', 'kettadu', 'kashta', 'moham', 'bejaar', 'kopa',
            'dukkha', 'thondare', 'samasyey', 'tappithu', 'kelsa',
            
            # Malayalam (Romanized)
            'mosham', 'chetta', 'kashttam', 'vishamam', 'vedana', 'kopam',
            'dukkham', 'preshnam', 'thettanu', 'patti', 'cherukkan',
            
            # Gujarati (Romanized)
            'khotu', 'kharab', 'gandu', 'bekaar', 'dukh', 'gussa',
            'takleef', 'problem', 'galat', 'bhari', 'muskeli',
            
            # Punjabi (Romanized)
            'mada', 'kharab', 'ganda', 'bekaar', 'nafrat', 'dukh',
            'gussa', 'pareshani', 'galat', 'buri', 'mushkil', 'panga',
            
            # Spanish
            'malo', 'terrible', 'horrible', 'odio', 'triste', 'peor',
            'decepcionante', 'feo', 'aburrido', 'enojado', 'enfermo', 'dolor',
            'problemas', 'fracaso', 'tonto', 'estupido', 'molesto'
        }
        
        # Intensifiers across all languages
        intensifiers = {
            # English
            'very', 'really', 'so', 'too', 'extremely', 'absolutely', 'totally',
            'completely', 'highly', 'deeply', 'truly', 'seriously', 'super',
            # Hindi
            'bahut', 'bohot', 'boht', 'itna', 'kitna', 'zyada', 'ekdam', 'bilkul',
            # Tamil
            'romba', 'mikka', 'periya', 'athigam',
            # Telugu
            'chala', 'chaala', 'bagaa',
            # Bengali
            'khub', 'onek', 'boro',
            # Marathi
            'khup', 'ekdum', 'pharach',
            # Kannada
            'tumba', 'thumba', 'bhaari',
            # Malayalam
            'valare', 'bhayankara', 'kure',
            # Gujarati
            'bahu', 'ghanun', 'ati',
            # Punjabi
            'bahut', 'bada', 'bohta',
            # Spanish
            'muy', 'mucho', 'demasiado', 'bastante', 'tan'
        }
        
        # Negation words across all languages
        negations = {
            # English
            'not', 'no', 'never', 'neither', 'nobody', 'nothing', 'nowhere',
            'hardly', 'barely', 'dont', "don't", 'doesnt', "doesn't", 'didnt',
            "didn't", 'wont', "won't", 'cant', "can't", 'cannot', 'isnt', "isn't",
            # Hindi
            'nahi', 'nhi', 'nahin', 'mat', 'na', 'mana', 'kabhi',
            # Tamil
            'illa', 'illai', 'vendam', 'koodathu', 'mudiyathu',
            # Telugu
            'ledu', 'kaadu', 'vaddu', 'kaadhu',
            # Bengali
            'na', 'noy', 'nei', 'kokhono',
            # Marathi
            'nahi', 'nako', 'kadhi',
            # Kannada
            'illa', 'beda', 'illaa',
            # Malayalam
            'illa', 'venda', 'aalla',
            # Gujarati
            'nathi', 'nahi', 'na',
            # Punjabi
            'nahi', 'na', 'nahin',
            # Spanish
            'no', 'nunca', 'nada', 'nadie', 'tampoco', 'jamas'
        }
        
        # Contrast words - these indicate that what comes AFTER is more important
        # "UI is good BUT performance is bad" => negative overall
        contrast_words = {
            # English
            'but', 'however', 'although', 'though', 'yet', 'still', 'except',
            'unfortunately', 'sadly', 'whereas', 'nevertheless', 'nonetheless',
            # Hindi
            'lekin', 'par', 'magar', 'parantu', 'kintu', 'phir',
            # Tamil
            'aana', 'aanal', 'endhalum',
            # Telugu
            'kani', 'kaani', 'aithe',
            # Bengali
            'kintu', 'tobe', 'tao',
            # Marathi
            'pan', 'parantu', 'matra',
            # Kannada
            'aadare', 'aadaroo',
            # Malayalam
            'pakshe', 'ennal',
            # Gujarati
            'pan', 'parantu',
            # Punjabi
            'par', 'lekin', 'parantu',
            # Spanish
            'pero', 'aunque', 'sino', 'embargo'
        }
        
        text_lower = text.lower()
        words = re.findall(r'\b\w+\b', text_lower)
        
        # Find if there's a contrast word - split sentiment analysis
        contrast_index = -1
        for i, word in enumerate(words):
            if word in contrast_words:
                contrast_index = i
                break
        
        pos_count = 0
        neg_count = 0
        pos_before_contrast = 0
        neg_before_contrast = 0
        pos_after_contrast = 0
        neg_after_contrast = 0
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
        
        # Count positive and negative words with contrast awareness
        for i, word in enumerate(words):
            # Check if preceded by negation (within 3 words)
            is_negated = False
            for j in range(max(0, i-3), i):
                if words[j] in negations:
                    is_negated = True
                    break
            
            # Determine if word is before or after contrast
            is_after_contrast = contrast_index >= 0 and i > contrast_index
            
            if word in positive_words:
                if is_negated:
                    if is_after_contrast:
                        neg_after_contrast += 1
                    else:
                        neg_before_contrast += 1
                else:
                    if is_after_contrast:
                        pos_after_contrast += 1
                    else:
                        pos_before_contrast += 1
            elif word in negative_words:
                if is_negated:
                    if is_after_contrast:
                        pos_after_contrast += 0.5
                    else:
                        pos_before_contrast += 0.5
                else:
                    if is_after_contrast:
                        neg_after_contrast += 1
                    else:
                        neg_before_contrast += 1
        
        # If there's a contrast word, what comes AFTER matters more (2x weight)
        if contrast_index >= 0:
            # Content after "but/lekin" is more important
            pos_count += pos_before_contrast * 0.4 + pos_after_contrast * 1.5
            neg_count += neg_before_contrast * 0.4 + neg_after_contrast * 1.5
        else:
            pos_count += pos_before_contrast + pos_after_contrast
            neg_count += neg_before_contrast + neg_after_contrast
        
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

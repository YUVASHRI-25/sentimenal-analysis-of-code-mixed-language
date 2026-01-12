"""
S0644 - Code-Mixed Language Sentiment Analysis API
Backend server using FastAPI
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from sentiment_analyzer import SentimentAnalyzer
from utils import preprocess_text, detect_language_mix

app = FastAPI(
    title="Code-Mixed Sentiment Analysis API",
    description="Sentiment analysis for code-mixed languages (Hinglish, Spanglish, etc.)",
    version="1.0.0"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize sentiment analyzer
analyzer = SentimentAnalyzer()


class TextInput(BaseModel):
    text: str
    language_pair: Optional[str] = "auto"  # e.g., "hi-en" for Hinglish


class BatchTextInput(BaseModel):
    texts: List[str]
    language_pair: Optional[str] = "auto"


class SentimentResponse(BaseModel):
    text: str
    sentiment: str
    confidence: float
    scores: dict
    detected_languages: List[str]
    preprocessed_text: str


class BatchSentimentResponse(BaseModel):
    results: List[SentimentResponse]
    summary: dict


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "running",
        "service": "Code-Mixed Sentiment Analysis API",
        "version": "1.0.0"
    }


@app.get("/api/health")
async def health_check():
    """API health check"""
    return {"status": "healthy", "model_loaded": analyzer.is_loaded}


@app.post("/api/analyze", response_model=SentimentResponse)
async def analyze_sentiment(input_data: TextInput):
    """
    Analyze sentiment of a single text input
    Supports code-mixed languages like Hinglish, Spanglish, etc.
    """
    try:
        if not input_data.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        # Preprocess the text
        preprocessed = preprocess_text(input_data.text)
        
        # Detect language mix
        detected_langs = detect_language_mix(input_data.text)
        
        # Analyze sentiment
        result = analyzer.analyze(preprocessed, input_data.language_pair)
        
        return SentimentResponse(
            text=input_data.text,
            sentiment=result["sentiment"],
            confidence=result["confidence"],
            scores=result["scores"],
            detected_languages=detected_langs,
            preprocessed_text=preprocessed
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analyze/batch", response_model=BatchSentimentResponse)
async def analyze_batch(input_data: BatchTextInput):
    """
    Analyze sentiment of multiple texts
    """
    try:
        if not input_data.texts:
            raise HTTPException(status_code=400, detail="Text list cannot be empty")
        
        results = []
        sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}
        
        for text in input_data.texts:
            preprocessed = preprocess_text(text)
            detected_langs = detect_language_mix(text)
            result = analyzer.analyze(preprocessed, input_data.language_pair)
            
            sentiment_counts[result["sentiment"]] += 1
            
            results.append(SentimentResponse(
                text=text,
                sentiment=result["sentiment"],
                confidence=result["confidence"],
                scores=result["scores"],
                detected_languages=detected_langs,
                preprocessed_text=preprocessed
            ))
        
        total = len(input_data.texts)
        summary = {
            "total": total,
            "positive": sentiment_counts["positive"],
            "negative": sentiment_counts["negative"],
            "neutral": sentiment_counts["neutral"],
            "positive_percent": round(sentiment_counts["positive"] / total * 100, 2),
            "negative_percent": round(sentiment_counts["negative"] / total * 100, 2),
            "neutral_percent": round(sentiment_counts["neutral"] / total * 100, 2)
        }
        
        return BatchSentimentResponse(results=results, summary=summary)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/supported-languages")
async def get_supported_languages():
    """Get list of supported language pairs"""
    return {
        "supported_pairs": [
            {"code": "auto", "name": "Auto-detect"},
            {"code": "hi-en", "name": "Hinglish (Hindi-English)"},
            {"code": "ta-en", "name": "Tanglish (Tamil-English)"},
            {"code": "te-en", "name": "Telugu-English"},
            {"code": "bn-en", "name": "Benglish (Bengali-English)"},
            {"code": "mr-en", "name": "Marathi-English"},
            {"code": "kn-en", "name": "Kannada-English"},
            {"code": "ml-en", "name": "Malayalam-English"},
            {"code": "gu-en", "name": "Gujarati-English"},
            {"code": "pa-en", "name": "Punjabi-English"},
            {"code": "es-en", "name": "Spanglish (Spanish-English)"}
        ]
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

# S0644 - Code-Mixed Language Sentiment Analysis

A full-stack application for sentiment analysis of code-mixed languages (Hinglish, Spanglish, Tanglish, etc.) using deep learning.

## 🌟 Features

- **Multi-language Support**: Analyze sentiment in code-mixed text (Hindi-English, Spanish-English, Tamil-English, etc.)
- **Real-time Analysis**: Get instant sentiment predictions with confidence scores
- **Batch Processing**: Analyze multiple texts at once with summary statistics
- **Visualization**: Beautiful charts showing sentiment distribution
- **Language Detection**: Automatic detection of mixed languages in text
- **Modern UI**: Sleek React-based interface with animations

## 🏗️ Project Structure

```
SENTIMENTAL/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── sentiment_analyzer.py   # ML model and analysis logic
│   ├── utils.py               # Text preprocessing utilities
│   └── requirements.txt       # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── services/          # API service layer
│   │   ├── App.jsx           # Main application
│   │   └── main.jsx          # Entry point
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the server:
   ```bash
   python main.py
   ```
   
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```
   
   The app will be available at `http://localhost:3000`

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/api/health` | API health status |
| POST | `/api/analyze` | Analyze single text |
| POST | `/api/analyze/batch` | Analyze multiple texts |
| GET | `/api/supported-languages` | List supported language pairs |

### Example Request

```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text": "Yaar ye movie bahut amazing thi!", "language_pair": "auto"}'
```

### Example Response

```json
{
  "text": "Yaar ye movie bahut amazing thi!",
  "sentiment": "positive",
  "confidence": 0.9234,
  "scores": {
    "positive": 0.9234,
    "negative": 0.0123,
    "neutral": 0.0643
  },
  "detected_languages": ["hi-romanized", "en"],
  "preprocessed_text": "yaar ye movie bahut amazing thi"
}
```

## 🌐 Supported Languages

| Code | Languages |
|------|-----------|
| hi-en | Hinglish (Hindi-English) |
| es-en | Spanglish (Spanish-English) |
| bn-en | Benglish (Bengali-English) |
| ta-en | Tanglish (Tamil-English) |
| te-en | Telugu-English |
| mr-en | Marathi-English |
| auto | Auto-detect |

## 🧠 Model Information

The system uses a multilingual transformer model (`xlm-roberta-base`) fine-tuned for sentiment analysis. It includes:

- **Primary Model**: CardiffNLP's `twitter-xlm-roberta-base-sentiment`
- **Fallback**: Rule-based sentiment analysis for offline scenarios
- **Preprocessing**: Custom text normalization for code-mixed content

## 🛠️ Technologies Used

### Backend
- FastAPI (Python web framework)
- Transformers (Hugging Face)
- PyTorch (Deep learning)
- Uvicorn (ASGI server)

### Frontend
- React 18
- Vite (Build tool)
- TailwindCSS (Styling)
- Chart.js (Visualizations)
- Framer Motion (Animations)
- Lucide React (Icons)

## 📊 Example Texts

Try these code-mixed examples:

1. **Hinglish (Positive)**: "Yaar ye movie bahut amazing thi! I loved it so much 🔥"
2. **Hinglish (Negative)**: "Kya bakwas hai ye, totally waste of time"
3. **Spanglish (Positive)**: "Me encanta this place, es muy bonito y peaceful"
4. **Tanglish (Neutral)**: "It's okay, but nalla iruku"

## 📝 License

This project is created for educational purposes as part of S0644 coursework.

## 👨‍💻 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

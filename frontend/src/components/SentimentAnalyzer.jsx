import { useState, useEffect } from 'react'
import { Send, Loader2, Sparkles, Languages } from 'lucide-react'
import { analyzeSentiment, getSupportedLanguages } from '../services/api'

function SentimentAnalyzer({ setResult, loading, setLoading }) {
  const [text, setText] = useState('')
  const [languagePair, setLanguagePair] = useState('auto')
  const [languages, setLanguages] = useState([])
  const [error, setError] = useState(null)

  useEffect(() => {
    loadLanguages()
  }, [])

  const loadLanguages = async () => {
    try {
      const data = await getSupportedLanguages()
      setLanguages(data.supported_pairs || [])
    } catch (err) {
      // Use default languages if API fails
      setLanguages([
        { code: 'auto', name: 'Auto-detect' },
        { code: 'hi-en', name: 'Hinglish (Hindi-English)' },
        { code: 'ta-en', name: 'Tanglish (Tamil-English)' },
        { code: 'te-en', name: 'Telugu-English' },
        { code: 'bn-en', name: 'Benglish (Bengali-English)' },
        { code: 'mr-en', name: 'Marathi-English' },
        { code: 'kn-en', name: 'Kannada-English' },
        { code: 'ml-en', name: 'Malayalam-English' },
        { code: 'gu-en', name: 'Gujarati-English' },
        { code: 'pa-en', name: 'Punjabi-English' },
        { code: 'es-en', name: 'Spanglish (Spanish-English)' },
      ])
    }
  }

  const handleAnalyze = async () => {
    if (!text.trim()) {
      setError('Please enter some text to analyze')
      return
    }

    setError(null)
    setLoading(true)
    
    try {
      const result = await analyzeSentiment(text, languagePair)
      setResult(result)
    } catch (err) {
      setError('Failed to analyze sentiment. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const exampleTexts = [
    "Yaar ye movie bahut amazing thi! I loved it so much 🔥",
    "This food is so kharab, bilkul bekar hai!",
    "Me encanta this place, es muy bonito y peaceful",
    "Kya bakwas hai ye, totally waste of time",
    "Today was bahut accha din, feeling so happy! 😊"
  ]

  const handleExampleClick = (example) => {
    setText(example)
    setError(null)
  }

  return (
    <div className="glass rounded-2xl p-6 mb-6">
      <div className="flex items-center gap-2 mb-4">
        <Sparkles className="w-5 h-5 text-primary-400" />
        <h2 className="text-lg font-semibold">Analyze Text</h2>
      </div>

      {/* Language Selection */}
      <div className="mb-4">
        <label className="flex items-center gap-2 text-sm text-slate-600 mb-2">
          <Languages className="w-4 h-4" />
          Language Pair
        </label>
        <select
          value={languagePair}
          onChange={(e) => setLanguagePair(e.target.value)}
          className="w-full md:w-auto bg-white border border-slate-300 rounded-lg px-4 py-2 text-slate-800 focus:outline-none focus:ring-2 focus:ring-primary-500"
        >
          {languages.map((lang) => (
            <option key={lang.code} value={lang.code}>
              {lang.name}
            </option>
          ))}
        </select>
      </div>

      {/* Text Input */}
      <div className="relative mb-4">
        <textarea
          value={text}
          onChange={(e) => {
            setText(e.target.value)
            setError(null)
          }}
          placeholder="Enter code-mixed text here... (e.g., 'Yaar ye bahut amazing hai!')"
          className="w-full h-40 bg-white border border-slate-300 rounded-xl p-4 text-slate-800 placeholder-slate-400 resize-none focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
        />
        <div className="absolute bottom-3 right-3 text-xs text-slate-500">
          {text.length} characters
        </div>
      </div>

      {/* Error Message */}
      {error && (
        <div className="mb-4 p-3 bg-red-500/10 border border-red-500/30 rounded-lg text-red-400 text-sm">
          {error}
        </div>
      )}

      {/* Analyze Button */}
      <button
        onClick={handleAnalyze}
        disabled={loading || !text.trim()}
        className="w-full py-3 bg-gradient-to-r from-primary-500 to-purple-500 rounded-xl font-medium text-white flex items-center justify-center gap-2 hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {loading ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Analyzing...
          </>
        ) : (
          <>
            <Send className="w-5 h-5" />
            Analyze Sentiment
          </>
        )}
      </button>

      {/* Example Texts */}
      <div className="mt-6">
        <p className="text-sm text-slate-600 mb-3">Try these examples:</p>
        <div className="flex flex-wrap gap-2">
          {exampleTexts.map((example, index) => (
            <button
              key={index}
              onClick={() => handleExampleClick(example)}
              className="text-xs px-3 py-1.5 bg-slate-100 border border-slate-200 rounded-full text-slate-700 hover:bg-slate-200 transition-colors truncate max-w-xs"
            >
              {example.length > 40 ? example.slice(0, 40) + '...' : example}
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}

export default SentimentAnalyzer

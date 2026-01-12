import { useState } from 'react'
import { Upload, FileText, Loader2, BarChart3, Trash2 } from 'lucide-react'
import { analyzeBatch } from '../services/api'
import { Doughnut, Bar } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
  CategoryScale,
  LinearScale,
  BarElement,
} from 'chart.js'

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement)

function BatchAnalyzer({ setBatchResults, batchResults, loading, setLoading }) {
  const [texts, setTexts] = useState([])
  const [inputText, setInputText] = useState('')
  const [error, setError] = useState(null)

  const addText = () => {
    if (inputText.trim()) {
      setTexts([...texts, inputText.trim()])
      setInputText('')
    }
  }

  const removeText = (index) => {
    setTexts(texts.filter((_, i) => i !== index))
  }

  const clearAll = () => {
    setTexts([])
    setBatchResults(null)
  }

  const handleFileUpload = (e) => {
    const file = e.target.files[0]
    if (file) {
      const reader = new FileReader()
      reader.onload = (event) => {
        const content = event.target.result
        const lines = content.split('\n').filter(line => line.trim())
        setTexts([...texts, ...lines])
      }
      reader.readAsText(file)
    }
  }

  const handleAnalyze = async () => {
    if (texts.length === 0) {
      setError('Please add at least one text to analyze')
      return
    }

    setError(null)
    setLoading(true)

    try {
      const result = await analyzeBatch(texts)
      setBatchResults(result)
    } catch (err) {
      setError('Failed to analyze batch. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const chartData = batchResults ? {
    labels: ['Positive', 'Negative', 'Neutral'],
    datasets: [{
      data: [
        batchResults.summary.positive,
        batchResults.summary.negative,
        batchResults.summary.neutral
      ],
      backgroundColor: ['#22c55e', '#ef4444', '#f59e0b'],
      borderWidth: 0,
    }]
  } : null

  return (
    <div className="space-y-6">
      {/* Input Section */}
      <div className="glass rounded-2xl p-6">
        <div className="flex items-center gap-2 mb-4">
          <FileText className="w-5 h-5 text-primary-400" />
          <h2 className="text-lg font-semibold">Batch Analysis</h2>
        </div>

        {/* Add Text Input */}
        <div className="flex gap-2 mb-4">
          <input
            type="text"
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && addText()}
            placeholder="Enter text and press Enter..."
            className="flex-1 bg-white border border-slate-300 rounded-lg px-4 py-2 text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <button
            onClick={addText}
            className="px-4 py-2 bg-primary-500 rounded-lg text-white hover:bg-primary-600 transition-colors"
          >
            Add
          </button>
        </div>

        {/* File Upload */}
        <div className="mb-4">
          <label className="flex items-center gap-2 px-4 py-3 bg-slate-50 border border-dashed border-slate-300 rounded-lg cursor-pointer hover:border-primary-500 transition-colors">
            <Upload className="w-5 h-5 text-slate-500" />
            <span className="text-slate-500">Upload text file (one text per line)</span>
            <input
              type="file"
              accept=".txt,.csv"
              onChange={handleFileUpload}
              className="hidden"
            />
          </label>
        </div>

        {/* Text List */}
        {texts.length > 0 && (
          <div className="mb-4">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm text-slate-600">{texts.length} texts added</span>
              <button
                onClick={clearAll}
                className="text-sm text-red-500 hover:text-red-600 flex items-center gap-1"
              >
                <Trash2 className="w-4 h-4" />
                Clear all
              </button>
            </div>
            <div className="max-h-40 overflow-y-auto space-y-2">
              {texts.map((text, index) => (
                <div
                  key={index}
                  className="flex items-center gap-2 p-2 bg-slate-50 border border-slate-200 rounded-lg"
                >
                  <span className="text-xs text-slate-500 w-6">{index + 1}.</span>
                  <span className="flex-1 text-sm text-slate-700 truncate">{text}</span>
                  <button
                    onClick={() => removeText(index)}
                    className="text-slate-400 hover:text-red-500"
                  >
                    ×
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Error */}
        {error && (
          <div className="mb-4 p-3 bg-red-500/10 border border-red-500/30 rounded-lg text-red-400 text-sm">
            {error}
          </div>
        )}

        {/* Analyze Button */}
        <button
          onClick={handleAnalyze}
          disabled={loading || texts.length === 0}
          className="w-full py-3 bg-gradient-to-r from-primary-500 to-purple-500 rounded-xl font-medium text-white flex items-center justify-center gap-2 hover:opacity-90 transition-opacity disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? (
            <>
              <Loader2 className="w-5 h-5 animate-spin" />
              Analyzing {texts.length} texts...
            </>
          ) : (
            <>
              <BarChart3 className="w-5 h-5" />
              Analyze All ({texts.length})
            </>
          )}
        </button>
      </div>

      {/* Results Section */}
      {batchResults && (
        <div className="glass rounded-2xl p-6">
          <h3 className="text-lg font-semibold mb-4">Batch Results</h3>

          {/* Summary Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-slate-100 border border-slate-200 rounded-xl p-4 text-center">
              <div className="text-2xl font-bold text-slate-800">{batchResults.summary.total}</div>
              <div className="text-xs text-slate-600">Total</div>
            </div>
            <div className="bg-green-50 border border-green-200 rounded-xl p-4 text-center">
              <div className="text-2xl font-bold text-green-600">
                {batchResults.summary.positive}
              </div>
              <div className="text-xs text-slate-600">Positive</div>
            </div>
            <div className="bg-red-50 border border-red-200 rounded-xl p-4 text-center">
              <div className="text-2xl font-bold text-red-600">
                {batchResults.summary.negative}
              </div>
              <div className="text-xs text-slate-600">Negative</div>
            </div>
            <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-4 text-center">
              <div className="text-2xl font-bold text-yellow-600">
                {batchResults.summary.neutral}
              </div>
              <div className="text-xs text-slate-600">Neutral</div>
            </div>
          </div>

          {/* Chart */}
          <div className="grid md:grid-cols-2 gap-6 mb-6">
            <div className="bg-slate-50 border border-slate-200 rounded-xl p-4">
              <h4 className="text-sm text-slate-600 mb-4 text-center">Distribution</h4>
              <div className="h-48">
                <Doughnut
                  data={chartData}
                  options={{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                      legend: {
                        position: 'bottom',
                        labels: { color: '#475569' }
                      }
                    }
                  }}
                />
              </div>
            </div>
            <div className="bg-slate-50 border border-slate-200 rounded-xl p-4">
              <h4 className="text-sm text-slate-600 mb-4 text-center">Percentage</h4>
              <div className="h-48">
                <Bar
                  data={{
                    labels: ['Positive', 'Negative', 'Neutral'],
                    datasets: [{
                      label: 'Percentage',
                      data: [
                        batchResults.summary.positive_percent,
                        batchResults.summary.negative_percent,
                        batchResults.summary.neutral_percent
                      ],
                      backgroundColor: ['#22c55e', '#ef4444', '#f59e0b'],
                    }]
                  }}
                  options={{
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                      legend: { display: false }
                    },
                    scales: {
                      y: {
                        beginAtZero: true,
                        max: 100,
                        ticks: { color: '#475569' },
                        grid: { color: '#e2e8f0' }
                      },
                      x: {
                        ticks: { color: '#475569' },
                        grid: { display: false }
                      }
                    }
                  }}
                />
              </div>
            </div>
          </div>

          {/* Individual Results */}
          <div>
            <h4 className="text-sm text-slate-600 mb-3">Individual Results</h4>
            <div className="space-y-2 max-h-60 overflow-y-auto">
              {batchResults.results.map((result, index) => (
                <div
                  key={index}
                  className={`p-3 rounded-lg border ${
                    result.sentiment === 'positive'
                      ? 'sentiment-positive'
                      : result.sentiment === 'negative'
                      ? 'sentiment-negative'
                      : 'sentiment-neutral'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <span className="text-sm truncate flex-1 mr-2">{result.text}</span>
                    <span className="text-xs font-medium uppercase">
                      {result.sentiment} ({(result.confidence * 100).toFixed(0)}%)
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default BatchAnalyzer

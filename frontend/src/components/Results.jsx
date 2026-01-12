import { motion } from 'framer-motion'
import { ThumbsUp, ThumbsDown, Minus, Languages, Sparkles, TrendingUp } from 'lucide-react'
import { Doughnut } from 'react-chartjs-2'
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js'

ChartJS.register(ArcElement, Tooltip, Legend)

function Results({ result }) {
  if (!result) return null

  const getSentimentIcon = () => {
    switch (result.sentiment) {
      case 'positive':
        return <ThumbsUp className="w-8 h-8" />
      case 'negative':
        return <ThumbsDown className="w-8 h-8" />
      default:
        return <Minus className="w-8 h-8" />
    }
  }

  const getSentimentColor = () => {
    switch (result.sentiment) {
      case 'positive':
        return 'from-green-500 to-emerald-400'
      case 'negative':
        return 'from-red-500 to-rose-400'
      default:
        return 'from-yellow-500 to-amber-400'
    }
  }

  const getSentimentBg = () => {
    switch (result.sentiment) {
      case 'positive':
        return 'sentiment-positive'
      case 'negative':
        return 'sentiment-negative'
      default:
        return 'sentiment-neutral'
    }
  }

  const chartData = {
    labels: ['Positive', 'Negative', 'Neutral'],
    datasets: [
      {
        data: [
          result.scores.positive * 100,
          result.scores.negative * 100,
          result.scores.neutral * 100
        ],
        backgroundColor: ['#22c55e', '#ef4444', '#f59e0b'],
        borderWidth: 0,
      },
    ],
  }

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom',
        labels: {
          color: '#475569',
          padding: 15,
          usePointStyle: true,
        },
      },
      tooltip: {
        callbacks: {
          label: (context) => `${context.label}: ${context.raw.toFixed(1)}%`
        }
      }
    },
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="glass rounded-2xl p-6"
    >
      <div className="flex items-center gap-2 mb-6">
        <Sparkles className="w-5 h-5 text-primary-400" />
        <h2 className="text-lg font-semibold">Analysis Results</h2>
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        {/* Main Sentiment Card */}
        <motion.div
          initial={{ scale: 0.9 }}
          animate={{ scale: 1 }}
          transition={{ duration: 0.3, delay: 0.1 }}
          className={`rounded-xl p-6 text-center border-2 ${getSentimentBg()}`}
        >
          <div className={`inline-flex items-center justify-center w-16 h-16 rounded-full bg-gradient-to-br ${getSentimentColor()} text-white mb-4`}>
            {getSentimentIcon()}
          </div>
          
          <h3 className="text-2xl font-bold capitalize mb-2">
            {result.sentiment}
          </h3>
          
          <div className="flex items-center justify-center gap-2 text-sm opacity-80">
            <TrendingUp className="w-4 h-4" />
            <span>Confidence: {(result.confidence * 100).toFixed(1)}%</span>
          </div>
        </motion.div>

        {/* Chart */}
        <motion.div
          initial={{ scale: 0.9 }}
          animate={{ scale: 1 }}
          transition={{ duration: 0.3, delay: 0.2 }}
          className="bg-slate-50 border border-slate-200 rounded-xl p-4"
        >
          <h4 className="text-sm text-slate-600 mb-4 text-center">Sentiment Distribution</h4>
          <div className="h-48">
            <Doughnut data={chartData} options={chartOptions} />
          </div>
        </motion.div>
      </div>

      {/* Detailed Scores */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.3, delay: 0.3 }}
        className="mt-6 grid grid-cols-3 gap-4"
      >
        <div className="bg-green-50 border border-green-200 rounded-xl p-4 text-center">
          <div className="text-2xl font-bold text-green-600">
            {(result.scores.positive * 100).toFixed(1)}%
          </div>
          <div className="text-xs text-slate-600">Positive</div>
        </div>
        <div className="bg-red-50 border border-red-200 rounded-xl p-4 text-center">
          <div className="text-2xl font-bold text-red-600">
            {(result.scores.negative * 100).toFixed(1)}%
          </div>
          <div className="text-xs text-slate-600">Negative</div>
        </div>
        <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-4 text-center">
          <div className="text-2xl font-bold text-yellow-600">
            {(result.scores.neutral * 100).toFixed(1)}%
          </div>
          <div className="text-xs text-slate-600">Neutral</div>
        </div>
      </motion.div>

      {/* Language Detection */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.3, delay: 0.4 }}
        className="mt-6 p-4 bg-slate-50 border border-slate-200 rounded-xl"
      >
        <div className="flex items-center gap-2 mb-3">
          <Languages className="w-4 h-4 text-primary-500" />
          <span className="text-sm font-medium text-slate-700">Detected Languages</span>
        </div>
        <div className="flex flex-wrap gap-2">
          {result.detected_languages.map((lang, index) => (
            <span
              key={index}
              className="px-3 py-1 bg-primary-100 border border-primary-200 rounded-full text-xs text-primary-700"
            >
              {lang.toUpperCase()}
            </span>
          ))}
        </div>
      </motion.div>

      {/* Original vs Preprocessed Text */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.3, delay: 0.5 }}
        className="mt-6 grid md:grid-cols-2 gap-4"
      >
        <div className="p-4 bg-slate-50 border border-slate-200 rounded-xl">
          <div className="text-xs text-slate-500 mb-2">Original Text</div>
          <p className="text-sm text-slate-800">{result.text}</p>
        </div>
        <div className="p-4 bg-slate-50 border border-slate-200 rounded-xl">
          <div className="text-xs text-slate-500 mb-2">Preprocessed Text</div>
          <p className="text-sm text-slate-600">{result.preprocessed_text}</p>
        </div>
      </motion.div>
    </motion.div>
  )
}

export default Results

import { useState } from 'react'
import Header from './components/Header'
import SentimentAnalyzer from './components/SentimentAnalyzer'
import BatchAnalyzer from './components/BatchAnalyzer'
import Results from './components/Results'
import Footer from './components/Footer'

function App() {
  const [activeTab, setActiveTab] = useState('single')
  const [result, setResult] = useState(null)
  const [batchResults, setBatchResults] = useState(null)
  const [loading, setLoading] = useState(false)

  return (
    <div className="min-h-screen flex flex-col">
      <Header />
      
      <main className="flex-1 container mx-auto px-4 py-8">
        {/* Tab Navigation */}
        <div className="flex justify-center mb-8">
          <div className="glass rounded-full p-1 flex gap-1">
            <button
              onClick={() => setActiveTab('single')}
              className={`px-6 py-2 rounded-full transition-all duration-300 ${
                activeTab === 'single'
                  ? 'bg-primary-500 text-white'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              Single Analysis
            </button>
            <button
              onClick={() => setActiveTab('batch')}
              className={`px-6 py-2 rounded-full transition-all duration-300 ${
                activeTab === 'batch'
                  ? 'bg-primary-500 text-white'
                  : 'text-slate-600 hover:text-slate-900'
              }`}
            >
              Batch Analysis
            </button>
          </div>
        </div>

        {/* Content */}
        <div className="max-w-4xl mx-auto">
          {activeTab === 'single' ? (
            <>
              <SentimentAnalyzer 
                setResult={setResult} 
                loading={loading} 
                setLoading={setLoading} 
              />
              {result && <Results result={result} />}
            </>
          ) : (
            <BatchAnalyzer 
              setBatchResults={setBatchResults}
              batchResults={batchResults}
              loading={loading}
              setLoading={setLoading}
            />
          )}
        </div>
      </main>

      <Footer />
    </div>
  )
}

export default App

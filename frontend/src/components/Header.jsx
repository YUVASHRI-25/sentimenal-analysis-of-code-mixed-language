import { Languages, Brain } from 'lucide-react'

function Header() {
  return (
    <header className="glass border-b border-slate-200">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-primary-400 to-purple-500 flex items-center justify-center glow-animation">
              <Brain className="w-7 h-7 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-bold gradient-text">
                S0644 Sentiment Analyzer
              </h1>
              <p className="text-xs text-slate-500">
                Code-Mixed Language Analysis
              </p>
            </div>
          </div>
          
          <div className="flex items-center gap-4">
            <div className="hidden md:flex items-center gap-2 text-sm text-slate-600">
              <Languages className="w-4 h-4" />
              <span>Hinglish • Spanglish • Tanglish</span>
            </div>
            
            <a 
              href="https://github.com" 
              target="_blank" 
              rel="noopener noreferrer"
              className="px-4 py-2 rounded-lg glass hover:bg-slate-100 transition-colors text-sm text-slate-700"
            >
              Documentation
            </a>
          </div>
        </div>
      </div>
    </header>
  )
}

export default Header

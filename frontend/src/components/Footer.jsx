import { Heart, Github } from 'lucide-react'

function Footer() {
  return (
    <footer className="glass border-t border-slate-200 py-6">
      <div className="container mx-auto px-4">
        <div className="flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2 text-sm text-slate-600">
            <span>S0644 - Code-Mixed Sentiment Analysis</span>
            <Heart className="w-4 h-4 text-red-400" />
          </div>
          
          <div className="flex items-center gap-6">
            <a
              href="#"
              className="text-sm text-slate-600 hover:text-slate-900 transition-colors"
            >
              About
            </a>
            <a
              href="#"
              className="text-sm text-slate-600 hover:text-slate-900 transition-colors"
            >
              API Docs
            </a>
            <a
              href="#"
              className="text-sm text-slate-600 hover:text-slate-900 transition-colors flex items-center gap-1"
            >
              <Github className="w-4 h-4" />
              GitHub
            </a>
          </div>
          
          <div className="text-xs text-slate-500">
            Supports: Hinglish • Spanglish • Tanglish • Benglish
          </div>
        </div>
      </div>
    </footer>
  )
}

export default Footer

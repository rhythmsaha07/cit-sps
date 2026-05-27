function App() {
  return (
    <div className="min-h-screen bg-cyber-bg text-gray-100 flex items-center justify-center">
      <div className="glass-card p-8 max-w-md w-full text-center">
        <h1 className="text-2xl font-bold text-white mb-2">
          CIT-SPS
        </h1>
        <p className="text-gray-400 mb-4">
          AI Criminal Investigation & Suspect Prediction System
        </p>
        <div className="inline-flex items-center gap-2 bg-green-500/10 
                        border border-green-500/30 text-green-400 
                        px-3 py-1 rounded-full text-sm">
          <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          System Online
        </div>
      </div>
    </div>
  )
}

export default App
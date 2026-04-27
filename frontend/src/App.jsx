import { useState } from 'react';
import ResultCard from './components/ResultCard';
import './index.css';

function App() {
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const handleScan = async () => {
    if (!input.trim()) return;
    
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch('http://127.0.0.1:5000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ input: input.trim() }),
      });

      if (!response.ok) {
        throw new Error(`Server responded with status: ${response.status}`);
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setResult({
        error: "Failed to connect to the analysis server. Please ensure the backend is running.",
      });
      console.error("Scan error:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleScan();
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>Cyber Shield</h1>
        <p>Advanced Phishing & Fraud Detection System</p>
      </header>

      <main>
        <section className="scanner-panel">
          <div className="input-group">
            <textarea
              placeholder="Enter a URL, email snippet, or suspicious message to analyze..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              disabled={loading}
            ></textarea>
            
            <button 
              className="scan-btn" 
              onClick={handleScan} 
              disabled={loading || !input.trim()}
            >
              {loading ? (
                <>
                  <div className="spinner"></div>
                  Analyzing...
                </>
              ) : (
                'Scan Now'
              )}
            </button>
          </div>
        </section>

        {result && (
          <section className="results-panel">
            <ResultCard result={result} />
          </section>
        )}
      </main>
    </div>
  );
}

export default App;

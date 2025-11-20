'use client';
import { useState } from 'react';
import { useAppState } from '../store/appState';
import EditorPanel from '../components/Editor/EditorPanel';
import MetaOptimizerPanel from '../components/MetaOptimizer/MetaOptimizerPanel';
import AltTagPanel from '../components/AltTagTool/AltTagPanel';
import CompetitorPanel from '../components/CompetitorAnalysis/CompetitorPanel';
import ExportPanel from '../components/ExportPanel/ExportPanel';

export default function Dashboard() {
  // Change state from htmlContent to targetURL
  const [targetURL, setTargetURL] = useState('');
  const [keyword, setKeyword] = useState('');
  
  const { startAnalysis, isLoading, error, analysisResults, resetState } = useAppState();

  const handleAnalyze = () => {
    // Validate the new inputs
    if (!targetURL || !keyword) {
      alert("Please provide a Target URL and a Target Keyword.");
      return;
    }
    // Pass the URL to startAnalysis
    startAnalysis(targetURL, keyword);
  };
  
  if (analysisResults) {
    return (
      <div className="max-w-7xl mx-auto p-4 grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Left Column (Editor) */}
        <div className="md:col-span-2 space-y-6">
          <h1 className="text-3xl font-bold text-gray-900">AI SEO Optimizer Dashboard</h1>
          <button onClick={resetState} className="btn btn-secondary">Start Over</button>
          <EditorPanel />
        </div>
        
        {/* Right Column (Tools) */}
        <div className="md:col-span-1 space-y-6">
          <CompetitorPanel />
          <MetaOptimizerPanel />
          <AltTagPanel />
          <ExportPanel />
        </div>
      </div>
    );
  }

  // Initial Upload Page
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="card w-full max-w-2xl">
        <h1 className="text-3xl font-bold text-center mb-6">AI SEO Optimizer</h1>
        <div className="space-y-4">
          <div>
            <label htmlFor="keyword" className="block text-sm font-medium text-gray-700 mb-1">
              Target Keyword
            </label>
            <input
              id="keyword"
              type="text"
              value={keyword}
              onChange={(e) => setKeyword(e.target.value)}
              placeholder="e.g., 'best react frameworks'"
              className="input"
            />
          </div>
          
          {/* --- THIS IS THE MODIFIED PART --- */}
          <div>
            <label htmlFor="url" className="block text-sm font-medium text-gray-700 mb-1">
              Target URL to Scrape
            </label>
            <input
              id="url"
              type="text"
              value={targetURL}
              onChange={(e) => setTargetURL(e.target.value)}
              placeholder="https://www.your-website.com/page-to-fix"
              className="input"
            />
          </div>
          {/* --- END OF MODIFIED PART --- */}
          
          <button
            onClick={handleAnalyze}
            disabled={isLoading}
            className="btn btn-primary w-full"
          >
            {isLoading ? 'Fetching & Analyzing...' : 'Analyze & Optimize'}
          </button>
          {error && <p className="text-red-500 text-center">{error}</p>}
        </div>
      </div>
    </div>
  );
}
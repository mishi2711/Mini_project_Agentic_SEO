'use client';
import { useAppState } from '../../store/appState';

export default function CompetitorPanel() {
  const { 
    targetKeyword, 
    competitorResults, 
    isAnalyzingCompetitors, 
    runCompetitorAnalysis 
  } = useAppState();

  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-4">Competitor Analysis</h2>
      
      {!competitorResults && (
        <button 
          onClick={runCompetitorAnalysis}
          disabled={isAnalyzingCompetitors}
          className="btn btn-primary w-full"
        >
          {isAnalyzingCompetitors ? 'Analyzing SERP...' : `Analyze Top 5 for "${targetKeyword}"`}
        </button>
      )}
      
      {competitorResults && (
        <div className="space-y-4">
          {competitorResults.map((result) => (
            <div key={result.rank} className="border-b pb-2">
              <h3 className="font-semibold text-blue-600">
                {result.rank}. {result.title}
              </h3>
              <a href={result.link} target="_blank" rel="noopener noreferrer" className="text-sm text-gray-500 truncate block">
                {result.link}
              </a>
              <div 
                className="text-sm mt-1 prose prose-sm"
                dangerouslySetInnerHTML={{ __html: result.ai_summary.replace(/\*/g, '') }} 
              />
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
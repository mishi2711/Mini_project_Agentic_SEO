'useclient';
import { useAppState } from '../../store/appState';

export default function AltTagPanel() {
  const { analysisResults, isOptimizing, runOptimization } = useAppState();

  if (!analysisResults || analysisResults.alt_tags_missing.length === 0) {
    return (
      <div className="card">
        <h2 className="text-xl font-semibold mb-2">Alt Tag Optimizer</h2>
        <p className="text-green-600">All images have alt tags. Good job!</p>
      </div>
    );
  }

  const { alt_tags_missing } = analysisResults;

  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-2">Alt Tag Optimizer</h2>
      <p className="text-red-600 mb-4">Found {alt_tags_missing.length} images missing alt tags.</p>
      
      <div className="space-y-3">
        {alt_tags_missing.map((tag) => (
          <div key={tag.id} className="border p-2 rounded">
            <p className="text-sm font-mono truncate">{tag.src}</p>
            <button 
              onClick={() => runOptimization(tag.id, 'alt', tag.src)}
              disabled={isOptimizing}
              className="btn btn-secondary btn-sm mt-1"
            >
              {isOptimizing ? 'Working...' : 'Suggest Alt Text'}
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
'use client';
import { useAppState } from '../../store/appState';

export default function MetaOptimizerPanel() {
  const { analysisResults, isOptimizing, runOptimization } = useAppState();
  
  if (!analysisResults) return null;

  const { title, title_id, meta_description_content, meta_description_id } = analysisResults;

  const handleOptimize = (id, type, text) => {
    runOptimization(id, type, text);
  };

  return (
    <div className="card space-y-4">
      <h2 className="text-xl font-semibold">Meta Tag Optimizer</h2>
      
      {/* Title Optimization */}
      <div>
        <h3 className="font-semibold">Title Tag</h3>
        <p className={`p-2 rounded ${!title ? 'bg-red-100 text-red-700' : 'bg-gray-100'}`}>
          {title || 'No title tag found!'}
        </p>
        <button 
          onClick={() => handleOptimize(title_id, 'title', title)}
          disabled={isOptimizing}
          className="btn btn-secondary btn-sm mt-2"
        >
          {isOptimizing ? 'Working...' : 'Optimize Title with AI'}
        </button>
      </div>
      
      {/* Meta Description Optimization */}
      <div>
        <h3 className="font-semibold">Meta Description</h3>
        <p className={`p-2 rounded ${!meta_description_content ? 'bg-red-100 text-red-700' : 'bg-gray-100'}`}>
          {meta_description_content || 'No meta description found!'}
        </p>
        <button 
          onClick={() => handleOptimize(meta_description_id, 'meta_description', meta_description_content)}
          disabled={isOptimizing}
          className="btn btn-secondary btn-sm mt-2"
        >
          {isOptimizing ? 'Working...' : 'Optimize Description with AI'}
        </button>
      </div>
    </div>
  );
}
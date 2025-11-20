import axios from 'axios';

// The URL where your FastAPI backend is running
const API_BASE_URL = 'http://localhost:8000'; 

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const seoApi = {
  // POST /analyze
  // This now sends target_url instead of html_content
  analyzeHTML: (target_url, target_keyword) => 
    api.post('/analyze', { target_url, target_keyword }),

  // POST /optimize/rewrite
  aiOptimize: (optimizationData) => 
    api.post('/optimize/rewrite', optimizationData),

  // POST /competitor
  analyzeCompetitors: (target_keyword) => 
    api.post('/competitor', { target_keyword }),

  // POST /keywords
  keywordTool: (keywordData) =>
    api.post('/keywords', keywordData),

  // POST /export
  getExportData: (final_html, diff_log) => 
    api.post('/export', { final_html, diff_log }),
};
import { create } from 'zustand';
import { seoApi } from '../api/seoApi';

const initialState = {
  initialHTML: '',
  currentHTML: '',
  targetKeyword: '',
  analysisResults: null,
  competitorResults: null,
  diffLog: {
    changed_elements: [],
    keywords_added: [],
    meta_suggestions: {},
    alt_tag_updates: {}
  },
  isLoading: false,
  isOptimizing: false,
  isAnalyzingCompetitors: false,
  error: null,
};

export const useAppState = create((set, get) => ({
  ...initialState,

  // --- ACTIONS ---

  setLoading: (key, value) => set({ [key]: value, error: null }),
  setError: (error) => set({ isLoading: false, isOptimizing: false, isAnalyzingCompetitors: false, error }),

  // 1. Start Analysis (now takes url instead of html)
  startAnalysis: async (url, keyword) => {
    set({ isLoading: true, error: null });
    try {
      // Pass the url and keyword to the updated API function
      const response = await seoApi.analyzeHTML(url, keyword);
      
      // Check for backend error
      if (response.data.status !== 'success') {
          throw new Error(response.data.message || 'Analysis failed');
      }

      const analysisData = response.data.data;
      
      set({
        initialHTML: analysisData.initial_html_with_ids,
        currentHTML: analysisData.initial_html_with_ids,
        targetKeyword: keyword,
        analysisResults: analysisData,
        isLoading: false,
      });
      
    } catch (err) {
      console.error("Analysis Error:", err);
      const errorMsg = err.response?.data?.detail || err.message || "Failed to analyze URL.";
      set({ isLoading: false, error: errorMsg });
    }
  },

  // 2. Run AI Optimization
  runOptimization: async (element_id, element_type, current_text) => {
    set({ isOptimizing: true, error: null });
    const { currentHTML, targetKeyword } = get();
    
    try {
      const response = await seoApi.aiOptimize({
        html_content: currentHTML,
        element_id,
        element_type,
        current_text,
        target_keyword: targetKeyword
      });
      
      const { updated_html, element_id: optimized_id, optimized_text } = response.data;
      
      set((state) => ({
        isOptimizing: false,
        currentHTML: updated_html, // Set the new HTML from backend
        // Log the change
        diffLog: {
          ...state.diffLog,
          changed_elements: [...state.diffLog.changed_elements, element_type],
          [`${element_type}_${optimized_id}`]: optimized_text,
        }
      }));
      
    } catch (err) {
      console.error("Optimization Error:", err);
      set({ isOptimizing: false, error: "Failed to optimize content." });
    }
  },

  // 3. Run Competitor Analysis
  runCompetitorAnalysis: async () => {
    set({ isAnalyzingCompetitors: true, error: null });
    const { targetKeyword } = get();
    
    try {
      const response = await seoApi.analyzeCompetitors(targetKeyword);
      set({
        competitorResults: response.data.results,
        isAnalyzingCompetitors: false,
      });
    } catch (err) {
      console.error("Competitor Analysis Error:", err);
      set({ isAnalyzingCompetitors: false, error: "Failed to analyze competitors." });
    }
  },

  // 4. Update HTML in state (for manual edits)
  updateCurrentHTML: (html) => set({ currentHTML: html }),
  
  // 5. Reset App
  resetState: () => set(initialState),
}));
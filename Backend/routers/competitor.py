from fastapi import APIRouter, HTTPException
from models.schema import CompetitorRequest
from services.serper_service import SerperService
from services.openai_service import OpenAIService
import requests # Used for fetching competitor content

router = APIRouter(prefix="/competitor")
serper_service = SerperService()
openai_service = OpenAIService()

@router.post("/")
def run_competitor_analysis(request: CompetitorRequest):
    """
    Fetches SERP results, then summarizes key content using AI.
    """
    try:
        serp_results = serper_service.fetch_serp_results(request.target_keyword, num_results=5)
        
        analysis_list = []
        for i, result in enumerate(serp_results):
            if not result.get("link"):
                continue

            # Step 2: Fetch the content of the competitor's page (simplified)
            try:
                # Basic content fetch - CAUTION: This can be blocked by websites!
                page_response = requests.get(result["link"], timeout=5)
                page_response.raise_for_status()
                # Use a small chunk of text to save on API tokens/time
                page_text_for_ai = page_response.text[:5000] 
                
            except requests.RequestException:
                # If we can't fetch the page, just summarize the SERP snippet
                page_text_for_ai = f"Title: {result['title']}. Snippet: {result['snippet']}"

            # Step 3: Use AI to summarize the key SEO elements
            ai_summary = openai_service.summarize_competitor_page(page_text_for_ai)
            
            analysis_list.append({
                "rank": i + 1,
                "title": result["title"],
                "link": result["link"],
                "ai_summary": ai_summary,
            })

        return {
            "status": "success",
            "keyword": request.target_keyword,
            "results": analysis_list
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Competitor analysis failed: {str(e)}")
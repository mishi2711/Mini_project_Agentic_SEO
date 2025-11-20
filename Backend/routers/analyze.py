from fastapi import APIRouter, HTTPException
from models.schema import HTMLInput
from services.seo_utils import parse_html_for_analysis, calculate_keyword_density, fetch_html_from_url

router = APIRouter(prefix="/analyze")

@router.post("/")
def analyze_html(data: HTMLInput):
    """
    Fetches HTML content from a URL, then analyzes it for SEO issues.
    """
    # 1. NEW: Fetch HTML from the URL
    html_content = fetch_html_from_url(data.target_url)

    # 2. Analyze the fetched HTML
    analysis_results = parse_html_for_analysis(html_content)
    
    # Handle fetch or parse error
    if analysis_results.get("error"):
        raise HTTPException(status_code=400, detail=analysis_results["error"])
    
    # 3. Add keyword density
    if data.target_keyword and analysis_results.get('all_text'):
        density = calculate_keyword_density(analysis_results['all_text'], data.target_keyword)
        analysis_results['keyword_density'] = round(density, 2)
    else:
        analysis_results['keyword_density'] = 0.0

    # 4. Clean up and return
    analysis_results.pop('all_text')
    
    return {
        "status": "success",
        "message": "HTML successfully analyzed.",
        "data": analysis_results
    }
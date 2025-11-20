from fastapi import APIRouter, HTTPException
# from ..models.schema import KeywordInput, KeywordReplacement, KeywordReplacementResponse
from models.schema import KeywordInput, KeywordReplacement, KeywordReplacementResponse
# from ..services.openai_service import OpenAIService
from services.openai_service import OpenAIService
# from ..services.seo_utils import calculate_keyword_density
from services.seo_utils import calculate_keyword_density

import re

router = APIRouter(prefix="/keywords")
openai_service = OpenAIService()

@router.post("/")
def process_keywords(data: KeywordInput):
    """
    Scans HTML for keyword density and offers replacement/smart rewrite options.
    """
    html_content = data.html_content
    keyword_list = data.keywords
    target_keyword = data.target_keyword
    
    if not html_content or not keyword_list or not target_keyword:
        raise HTTPException(status_code=400, detail="HTML content, keyword list, and target keyword are required.")

    replacements: List[KeywordReplacement] = []
    current_html = html_content

    # Density Calculation (simple, based on provided text)
    # This just calculates density, it doesn't use it for replacement yet
    density = calculate_keyword_density(html_content, target_keyword)
    
    # 1. Identify a less relevant keyword (first one in the list that isn't the target)
    less_relevant_keyword = next((kw for kw in keyword_list if kw.lower() != target_keyword.lower()), None)

    if less_relevant_keyword:
        # Find all occurrences of the less relevant keyword
        count = len(re.findall(r'\b' + re.escape(less_relevant_keyword) + r'\b', current_html, re.IGNORECASE))
        
        if count > 0:
            if data.smart_replace:
                # AI Smart Replace
                # This is highly complex. For an API response, we'll demonstrate one smart rewrite.
                # In a real app, the frontend would pass the specific element/sentence to rewrite.
                
                # Find a sentence containing the keyword (simple split/join)
                # Note: This regex is basic and won't handle all edge cases
                sentences = re.split(r'([.!?])\s*', current_html)
                sentence_to_rewrite = next((s for s in sentences if less_relevant_keyword.lower() in s.lower()), None)
                
                if sentence_to_rewrite:
                    rewritten_sentence = openai_service.smart_keyword_rewrite(
                        sentence=sentence_to_rewrite,
                        old_keyword=less_relevant_keyword,
                        new_keyword=target_keyword
                    )
                    
                    # Apply the rewrite to the HTML (simple string replace for the sentence)
                    current_html = current_html.replace(sentence_to_rewrite, rewritten_sentence, 1)
                    
                    replacements.append(KeywordReplacement(
                        original_text=sentence_to_rewrite,
                        replacement_text=rewritten_sentence,
                        count=1 
                    ))
                
            else:
                # Simple mass find/replace
                current_html = re.sub(r'\b' + re.escape(less_relevant_keyword) + r'\b', target_keyword, current_html, flags=re.IGNORECASE)
                
                replacements.append(KeywordReplacement(
                    original_text=less_relevant_keyword,
                    replacement_text=target_keyword,
                    count=count 
                ))

    return KeywordReplacementResponse(
        updated_html=current_html,
        replacements=replacements
    )
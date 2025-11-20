from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class HTMLInput(BaseModel):
    # This line is the only change in this file
    target_url: str 
    target_keyword: Optional[str] = None
    
class KeywordInput(BaseModel):
    html_content: str
    keywords: List[str]
    target_keyword: Optional[str] = None
    smart_replace: bool = False

class OptimizationRequest(BaseModel):
    html_content: str
    element_id: str
    element_type: str # 'title', 'h1', 'p', 'alt', 'meta_description'
    current_text: str
    target_keyword: Optional[str] = None
    
class CompetitorRequest(BaseModel):
    target_keyword: str
    
class ExportData(BaseModel):
    final_html: str
    diff_log: Dict[str, Any]
    
class KeywordReplacement(BaseModel):
    original_text: str
    replacement_text: str
    count: int
    
class KeywordReplacementResponse(BaseModel):
    updated_html: str
    replacements: List[KeywordReplacement]
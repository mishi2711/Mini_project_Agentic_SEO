from fastapi import APIRouter, HTTPException
from models.schema import OptimizationRequest
# from ..services.openai_service import OpenAIService
from services.openai_service import OpenAIService


router = APIRouter(prefix="/optimize")
openai_service = OpenAIService()

@router.post("/rewrite")
def ai_rewrite_text(request: OptimizationRequest):
    """
    Uses AI to rewrite a title, heading, or paragraph based on context.
    """
    try:
        if request.element_type in ['title', 'h1', 'h2', 'h3', 'p']:
            optimized_text = openai_service.rewrite_content(
                element_type=request.element_type,
                content=request.current_text,
                keyword=request.target_keyword
            )
        elif request.element_type in ['meta_title', 'meta_description']:
             optimized_text = openai_service.generate_meta_tag(
                tag_type=request.element_type.split('_')[1],
                page_content=request.html_content,
                keyword=request.target_keyword
            )
        elif request.element_type == 'alt':
            # For alt tags, the current_text holds the image/video context
            optimized_text = openai_service.suggest_alt_text(
                image_context=request.current_text, 
                keyword=request.target_keyword
            )
        else:
            raise HTTPException(status_code=400, detail="Invalid element type for optimization.")

        return {
            "status": "success",
            "original_text": request.current_text,
            "optimized_text": optimized_text,
            "element_id": request.element_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
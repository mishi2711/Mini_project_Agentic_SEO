from fastapi import APIRouter
from models.schema import ExportData

router = APIRouter(prefix="/export")

@router.post("/")
def export_results(data: ExportData):
    """
    Receives the final HTML and diff log and returns them packaged for
    the frontend to trigger a download.
    """
    
    return {
        "status": "ready",
        "message": "Export data prepared.",
        "files": {
            "html": {
                "filename": "optimized.html",
                "content": data.final_html
            },
            "json": {
                "filename": "changes.json",
                "content": data.diff_log
            }
        }
    }
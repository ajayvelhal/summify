from fastapi import APIRouter,HTTPException
from app.services.scraper import fetch_text_from_url
from app.services.summarizer import generate_summary
router = APIRouter()

@router.post("/summarize")
async def summarize_content(url: str):
    text = fetch_text_from_url(url)

    if not text:
        return HTTPException(status_code=400, detail="Failed to fetch content from the provided URL.")
      
    summary = generate_summary(text)
    return {"summary": summary}

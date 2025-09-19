import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from services.document_processor import DocumentProcessor
from services.openai_service import OpenAIService
from utils.validators import validate_docx_file
import asyncio

logger = logging.getLogger(__name__)

upload_router = APIRouter()

doc_processor = DocumentProcessor()
openai_service = OpenAIService()

@upload_router.post("/upload", response_class=HTMLResponse)
async def upload_document(file: UploadFile = File(...)):
    """Process uploaded .docx file and return HTML newspaper layout."""

    try:
        logger.info(f"Processing uploaded file: {file.filename}")

        # Read file content
        file_content = await file.read()

        # Validate file
        validate_docx_file(file_content, file.filename)

        # Extract articles from document
        articles = doc_processor.process_docx(file_content)

        if not articles:
            raise HTTPException(status_code=400, detail="No articles found in document")

        # Process articles: fix typos
        corrected_articles = []
        for article in articles:
            corrected_article = article.copy()

            # Fix typos in title
            if article["title"]:
                corrected_article["title"] = await asyncio.to_thread(
                    openai_service.fix_typos, article["title"]
                )

            # Fix typos in content
            if article["content"]:
                corrected_article["content"] = await asyncio.to_thread(
                    openai_service.fix_typos, article["content"]
                )

            corrected_articles.append(corrected_article)

        # Generate HTML layout
        html_content = await asyncio.to_thread(
            openai_service.generate_html_with_openai, corrected_articles
        )

        logger.info("Successfully generated HTML newspaper layout")
        return HTMLResponse(content=html_content)

    except Exception as e:
        logger.error(f"Error processing document: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@upload_router.get("/download/{filename}")
async def download_html(filename: str):
    """Download generated HTML file."""
    # This endpoint can be used to serve generated HTML files
    # Implementation depends on how you want to store/serve files
    raise HTTPException(status_code=501, detail="Download endpoint not yet implemented")
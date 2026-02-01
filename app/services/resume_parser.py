import io
import logging
import pdfplumber
from typing import Optional, Dict, Any
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)

async def parse_resume(uploaded_file) -> str:
    """
    Extract text from an uploaded PDF resume.
    
    Args:
        uploaded_file: The uploaded file object from FastAPI
        
    Returns:
        str: Extracted text from the resume
        
    Raises:
        HTTPException: If the file is empty, corrupted, or cannot be parsed
    """
    try:
        # Read the file content
        file_content = await uploaded_file.read()
        
        # Check if file is empty
        if not file_content:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The uploaded file is empty"
            )
            
        # Try to parse the PDF
        try:
            with pdfplumber.open(io.BytesIO(file_content)) as pdf:
                # Extract text from each page
                text_pages = []
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_pages.append(page_text)
                
                # Combine all pages with double newlines
                full_text = "\n\n".join(text_pages).strip()
                
                # Check if we got any text
                if not full_text:
                    raise ValueError("The PDF does not contain any extractable text")
                    
                return full_text
                
        except pdfplumber.pdfminer.pdfdocument.PDFSyntaxError as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid PDF file: {str(e)}"
            )
            
    except Exception as e:
        logger.error(f"Error parsing resume: {str(e)}", exc_info=True)
        if not isinstance(e, HTTPException):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to parse the resume: {str(e)}"
            )
        raise

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from fastapi.responses import JSONResponse
from typing import Optional
import logging

from app.services.resume_parser import parse_resume
from app.services.skill_extractor import extract_skills
from app.services.matcher import calculate_match_score
from app.services.ai_feedback import generate_ai_feedback
from app.models.schemas import AnalysisResponse, ErrorResponse
from app.config import get_settings
from app.utils.file_validation import validate_file

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post(
    "/analyze",
    response_model=AnalysisResponse,
    responses={
        200: {"description": "Analysis completed successfully"},
        400: {"model": ErrorResponse, "description": "Invalid input"},
        422: {"model": ErrorResponse, "description": "Validation error"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def analyze_resume(
    resume: UploadFile = File(..., description="Resume file (PDF)"),
    job_description: str = Form(..., description="Job description text"),
    settings=Depends(get_settings)
):
    """
    Analyze a resume against a job description and provide matching score and AI feedback.
    
    This endpoint accepts a PDF resume and a job description, then returns:
    - Match score (0-100%)
    - Matched skills
    - Missing skills
    - AI-generated feedback
    """
    try:
        # Validate the uploaded file
        validate_file(resume, settings.allowed_file_types, settings.max_upload_size)
        
        # Parse resume text
        resume_text = await parse_resume(resume)
        
        # Extract skills from resume and job description
        resume_skills = extract_skills(resume_text, source_type='resume')
        job_skills = extract_skills(job_description, source_type='job_description')
        
        # Calculate match score and get matched/missing skills
        match_result = calculate_match_score(resume_skills, job_skills)
        
        # Generate AI feedback
        ai_feedback = await generate_ai_feedback(
            resume_text=resume_text,
            job_description=job_description,
            matched_skills=match_result["matched_skills"],
            missing_skills=match_result["missing_skills"]
        )
        
        # Prepare and return the response
        return {
            "match_score": match_result["match_score"],
            "matched_skills": match_result["matched_skills"],
            "missing_skills": match_result["missing_skills"],
            "ai_feedback": ai_feedback
        }
        
    except HTTPException as he:
        # Re-raise HTTP exceptions (e.g., validation errors)
        raise he
        
    except Exception as e:
        logger.error(f"Error processing resume: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "An error occurred while processing your request", "error": str(e)}
        )

# Health check endpoint
@router.get("/health")
async def health_check():
    """Health check endpoint for monitoring."""
    return {"status": "ok"}

from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional, Dict, Any
from enum import Enum

class AnalysisResponse(BaseModel):
    """Response model for the resume analysis endpoint"""
    match_score: float = Field(..., description="Percentage match between resume and job description (0-100)")
    matched_skills: List[str] = Field(..., description="List of skills that match between resume and job description")
    missing_skills: List[str] = Field(..., description="List of skills in job description missing from resume")
    ai_feedback: str = Field(..., description="AI-generated feedback on resume match with job description")

    class Config:
        json_schema_extra = {
            "example": {
                "match_score": 75.5,
                "matched_skills": ["Python", "FastAPI", "Docker"],
                "missing_skills": ["Kubernetes", "AWS"],
                "ai_feedback": "## Strengths\n- Strong experience with Python and FastAPI..."
            }
        }

class ErrorResponse(BaseModel):
    """Standard error response model"""
    message: str = Field(..., description="Error message")
    error: Optional[str] = Field(None, description="Detailed error information")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Error processing request",
                "error": "Invalid file format. Only PDF files are accepted."
            }
        }

class HealthCheckResponse(BaseModel):
    """Health check response model"""
    status: str = Field(..., description="Service status")
    environment: str = Field(..., description="Current environment (e.g., development, production)")
    debug: bool = Field(..., description="Debug mode status")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "environment": "development",
                "debug": True
            }
        }

class FileValidationError(ValueError):
    """Custom error for file validation failures"""
    def __init__(self, detail: str):
        self.detail = detail
        super().__init__(detail)

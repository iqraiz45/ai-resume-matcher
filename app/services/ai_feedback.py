import os
import json
import logging
from typing import Dict, List, Optional
import openai
from openai import OpenAI
from ..config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

# Initialize OpenAI client (configured for OpenRouter)
client = OpenAI(
    api_key=settings.openai_api_key,
    base_url="https://openrouter.ai/api/v1"
)

async def generate_ai_feedback(
    resume_text: str,
    job_description: str,
    matched_skills: List[str],
    missing_skills: List[str],
    model: str = "openai/gpt-3.5-turbo",
    temperature: float = 0.4
) -> str:
    """
    Generate AI-powered feedback for a resume based on job description.
    
    Args:
        resume_text: Text content of the resume
        job_description: Job description text
        matched_skills: List of skills that match between resume and job
        missing_skills: List of skills in job description missing from resume
        model: OpenAI model to use
        temperature: Controls randomness (0-1, lower is more deterministic)
        
    Returns:
        Formatted feedback string with analysis and recommendations
    """
    try:
        # Prepare the prompt for the AI
        system_prompt = """You are an experienced technical recruiter with deep knowledge of tech hiring 
        and resume optimization. Provide concise, actionable feedback on how well the resume matches 
        the job description, focusing on strengths, weaknesses, and specific improvements."""
        
        user_prompt = f"""Analyze this resume against the job description and provide structured feedback:
        
        RESUME:
        {resume_text[:10000]}  # Limit resume text to avoid token limits
        
        JOB DESCRIPTION:
        {job_description}
        
        MATCHED SKILLS: {', '.join(matched_skills) if matched_skills else 'None'}
        MISSING SKILLS: {', '.join(missing_skills) if missing_skills else 'None'}
        
        Provide feedback in the following format:
        
        ## Strengths
        - List 2-3 key strengths in the resume that align with the job requirements.
        
        ## Areas for Improvement
        - List 2-3 specific areas where the resume could be improved to better match the job.
        
        ## Skill Gap Analysis
        - For each missing skill, suggest how the candidate could address this gap (e.g., online courses, projects).
        
        ## Resume Enhancement Tips
        - Provide 3-5 specific suggestions to improve the resume's impact and relevance to this job.
        
        ## 30-Day Learning Plan
        - Create a brief 30-day learning plan to help the candidate prepare for this role.
        """
        
        # Call the OpenAI API
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=1500
        )
        
        # Extract and return the generated feedback
        feedback = response.choices[0].message.content
        return feedback.strip()
        
    except Exception as e:
        logger.error(f"Error generating AI feedback: {str(e)}")
        # Fallback to a generic response if AI service fails
        return """## Unable to generate detailed feedback at this time.
        
        Our AI analysis service is currently unavailable. Here are some general tips:
        
        - Review the job description carefully and ensure your resume highlights relevant skills and experiences.
        - Consider adding any missing skills through online courses or projects.
        - Tailor your resume to use keywords from the job description.
        - Highlight achievements with quantifiable results.
        """

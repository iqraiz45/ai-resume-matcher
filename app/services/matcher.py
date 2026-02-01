from typing import List, Dict, Any
import logging
from rapidfuzz import fuzz

logger = logging.getLogger(__name__)

def calculate_match_score(
    resume_skills: List[str], 
    job_skills: List[str],
    min_similarity: float = 0.8
) -> Dict[str, Any]:
    """
    Calculate the match score between resume skills and job requirements.
    
    Args:
        resume_skills: List of skills extracted from the resume
        job_skills: List of skills required for the job
        min_similarity: Minimum similarity ratio (0-1) to consider skills as matching
        
    Returns:
        Dictionary containing:
        - match_score: Percentage match (0-100)
        - matched_skills: List of matched skills
        - missing_skills: List of missing skills
    """
    if not job_skills:
        return {
            "match_score": 0.0,
            "matched_skills": [],
            "missing_skills": []
        }
    
    # Convert all skills to lowercase for case-insensitive matching
    resume_skills_lower = [skill.lower() for skill in resume_skills]
    job_skills_lower = [skill.lower() for skill in job_skills]
    
    matched = []
    missing = []
    
    # Check each job skill against resume skills
    for job_skill in job_skills_lower:
        # Find the best match in resume skills
        best_match = None
        best_ratio = 0
        
        for resume_skill in resume_skills_lower:
            # Calculate similarity ratio
            ratio = fuzz.ratio(job_skill, resume_skill) / 100.0
            
            # Update best match if current ratio is higher
            if ratio > best_ratio and ratio >= min_similarity:
                best_ratio = ratio
                best_match = resume_skill
        
        # If a good match is found, add to matched skills
        if best_match:
            # Find the original case version of the skill
            original_skill = resume_skills[resume_skills_lower.index(best_match)]
            matched.append(original_skill)
        else:
            # Find the original case version of the job skill
            original_job_skill = job_skills[job_skills_lower.index(job_skill)]
            missing.append(original_job_skill)
    
    # Calculate match score as percentage
    match_score = (len(matched) / len(job_skills)) * 100 if job_skills else 0
    
    # Ensure we don't have duplicate skills (case-insensitive)
    unique_matched = []
    seen = set()
    for skill in matched:
        lower_skill = skill.lower()
        if lower_skill not in seen:
            seen.add(lower_skill)
            unique_matched.append(skill)
    
    return {
        "match_score": round(match_score, 2),
        "matched_skills": unique_matched,
        "missing_skills": missing
    }

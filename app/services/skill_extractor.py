import re
import logging
from typing import List, Set
from openai import OpenAI
from ..config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

# Initialize OpenAI client (configured for OpenRouter)
client = OpenAI(
    api_key=settings.openai_api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Common technical skills keywords for fallback extraction
TECH_SKILLS = {
    'python', 'java', 'javascript', 'typescript', 'react', 'node.js', 'angular', 'vue.js',
    'html', 'css', 'sql', 'nosql', 'mongodb', 'postgresql', 'mysql', 'oracle',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github',
    'machine learning', 'artificial intelligence', 'deep learning', 'nlp', 'data science',
    'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy', 'matplotlib',
    'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'devops',
    'linux', 'ubuntu', 'windows', 'macos', 'bash', 'powershell', 'shell scripting',
    'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'swift', 'kotlin', 'scala',
    'django', 'flask', 'spring', 'express.js', 'laravel', 'rails', 'next.js',
    'mongodb', 'redis', 'elasticsearch', 'rabbitmq', 'kafka', 'nginx', 'apache',
    'tableau', 'power bi', 'excel', 'word', 'powerpoint', 'jira', 'confluence',
    'slack', 'teams', 'zoom', 'trello', 'asana', 'notion', 'figma', 'sketch'
}

def extract_skills(text: str, source_type: str = 'resume') -> List[str]:
    """
    Extract skills from text using OpenAI API with fallback to keyword matching.
    
    Args:
        text: The text to extract skills from (resume or job description)
        source_type: Type of source ('resume' or 'job_description')
        
    Returns:
        List of extracted skills
    """
    try:
        # Use OpenAI for skill extraction
        skills = _extract_skills_with_ai(text, source_type)
        if skills:
            return skills
    except Exception as e:
        logger.warning(f"AI skill extraction failed: {str(e)}. Using fallback method.")
    
    # Fallback to keyword-based extraction
    return _extract_skills_with_keywords(text)

def _extract_skills_with_ai(text: str, source_type: str) -> List[str]:
    """
    Extract skills using OpenAI API.
    """
    try:
        prompt = f"""
        Extract technical and professional skills from this {source_type}. 
        Return only a comma-separated list of skills. Be specific and include:
        - Programming languages
        - Frameworks and libraries
        - Tools and technologies
        - Cloud platforms
        - Databases
        - Methodologies
        - Soft skills if relevant
        
        Text:
        {text[:3000]}
        
        Skills:
        """
        
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a skilled technical recruiter. Extract relevant skills from job descriptions and resumes. Return only the skills, no explanations."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=300
        )
        
        skills_text = response.choices[0].message.content.strip()
        
        # Parse the response into a list
        skills = []
        for skill in skills_text.split(','):
            skill = skill.strip().lower()
            if skill and len(skill) > 1:
                skills.append(skill)
        
        return list(set(skills))  # Remove duplicates
        
    except Exception as e:
        logger.error(f"Error in AI skill extraction: {str(e)}")
        return []

def _extract_skills_with_keywords(text: str) -> List[str]:
    """
    Extract skills using keyword matching as a fallback method.
    """
    text_lower = text.lower()
    found_skills = set()
    
    # Direct keyword matching
    for skill in TECH_SKILLS:
        # Use word boundaries to avoid partial matches
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
    
    # Look for common skill patterns
    patterns = [
        r'\b(\w+\s*(?:js|script|sql|api|framework|library|tool|platform))\b',
        r'\b(experience with|proficient in|skilled in|knowledge of|expert in)\s+(\w+(?:\s+\w+)*)\b',
        r'\b(\d+\+?\s*years?\s+(?:of\s+)?experience\s+(?:in|with|as)\s+(\w+(?:\s+\w+)*))\b'
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text_lower)
        for match in matches:
            if isinstance(match, tuple):
                match = match[-1]  # Take the last group which is usually the skill
            if len(match) > 2 and len(match) < 50:  # Reasonable skill length
                found_skills.add(match.strip())
    
    return list(found_skills)

def normalize_skills(skills: List[str]) -> List[str]:
    """
    Normalize skill names by removing common variations.
    """
    normalized = []
    
    for skill in skills:
        skill = skill.lower().strip()
        
        # Common normalizations
        normalizations = {
            'javascript': 'javascript',
            'js': 'javascript',
            'typescript': 'typescript',
            'ts': 'typescript',
            'python': 'python',
            'py': 'python',
            'java': 'java',
            'c++': 'c++',
            'c#': 'c#',
            'node': 'node.js',
            'nodejs': 'node.js',
            'react': 'react',
            'reactjs': 'react',
            'angular': 'angular',
            'vue': 'vue.js',
            'docker': 'docker',
            'kubernetes': 'kubernetes',
            'k8s': 'kubernetes',
            'aws': 'aws',
            'azure': 'azure',
            'gcp': 'gcp',
            'git': 'git',
            'github': 'github',
            'sql': 'sql',
            'nosql': 'nosql',
            'mongodb': 'mongodb',
            'postgresql': 'postgresql',
            'mysql': 'mysql',
        }
        
        normalized_skill = normalizations.get(skill, skill)
        if normalized_skill and len(normalized_skill) > 1:
            normalized.append(normalized_skill)
    
    return list(set(normalized))  # Remove duplicates

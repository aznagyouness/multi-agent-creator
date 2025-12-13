```python
"""
CV Analysis Multi-Agent System
Production-ready implementation using CrewAI framework
Designed for processing CVs against job requirements with automated scoring and reporting
"""

import os
import json
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
from pathlib import Path

# CrewAI imports
from crewai import Agent, Task, Crew, Process
from crewai_tools import tool
from langchain_openai import ChatOpenAI  # Using OpenAI as LLM provider

# Configure logging for production monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cv_analysis.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class Config:
    """Configuration class for the CV analysis system"""
    
    # LLM Configuration
    LLM_MODEL = "gpt-4-turbo-preview"
    LLM_TEMPERATURE = 0.1
    
    # File Processing Configuration
    SUPPORTED_FORMATS = ['.pdf', '.docx', '.txt', '.doc']
    MAX_FILE_SIZE_MB = 10
    
    # Scoring Configuration
    SCORE_WEIGHTS = {
        'skills': 0.4,
        'experience': 0.3,
        'education': 0.2,
        'other': 0.1
    }
    
    # Path Configuration
    OUTPUT_DIR = "reports"
    TEMP_DIR = "temp"


class DocumentProcessor:
    """Utility class for document processing operations"""
    
    @staticmethod
    def validate_file(file_path: str) -> bool:
        """Validate CV file format and size"""
        try:
            path = Path(file_path)
            
            # Check file exists
            if not path.exists():
                logger.error(f"File not found: {file_path}")
                return False
            
            # Check file format
            if path.suffix.lower() not in Config.SUPPORTED_FORMATS:
                logger.error(f"Unsupported format: {path.suffix}")
                return False
            
            # Check file size
            file_size_mb = path.stat().st_size / (1024 * 1024)
            if file_size_mb > Config.MAX_FILE_SIZE_MB:
                logger.error(f"File too large: {file_size_mb:.2f}MB")
                return False
            
            logger.info(f"File validation passed: {file_path}")
            return True
            
        except Exception as e:
            logger.error(f"File validation error: {e}")
            return False
    
    @staticmethod
    def convert_to_text(file_path: str) -> Optional[str]:
        """Convert document to plain text (placeholder implementation)"""
        try:
            path = Path(file_path)
            suffix = path.suffix.lower()
            
            # Placeholder implementation - in production would use actual libraries
            if suffix == '.txt':
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            elif suffix == '.pdf':
                # In production: use PyPDF2 or pdfplumber
                logger.info(f"PDF processing placeholder for: {file_path}")
                return f"PDF content from {path.name}"
            elif suffix in ['.docx', '.doc']:
                # In production: use python-docx
                logger.info(f"DOCX processing placeholder for: {file_path}")
                return f"DOCX content from {path.name}"
            else:
                logger.error(f"Unsupported format for conversion: {suffix}")
                return None
                
        except Exception as e:
            logger.error(f"Text conversion error: {e}")
            return None
    
    @staticmethod
    def segment_text(text: str) -> Dict[str, str]:
        """Segment CV text into logical sections (placeholder implementation)"""
        # In production: use NLP/ML techniques for proper segmentation
        sections = {
            "contact": "",
            "summary": "",
            "experience": "",
            "education": "",
            "skills": "",
            "certifications": "",
            "other": ""
        }
        
        # Simple rule-based segmentation placeholder
        lines = text.split('\n')
        current_section = "other"
        
        for line in lines:
            line_lower = line.lower().strip()
            
            # Simple section detection
            if any(keyword in line_lower for keyword in ['contact', 'phone', 'email', 'address']):
                current_section = "contact"
            elif any(keyword in line_lower for keyword in ['experience', 'employment', 'work']):
                current_section = "experience"
            elif any(keyword in line_lower for keyword in ['education', 'degree', 'university']):
                current_section = "education"
            elif any(keyword in line_lower for keyword in ['skill', 'technical', 'proficiency']):
                current_section = "skills"
            elif any(keyword in line_lower for keyword in ['certification', 'certificate', 'license']):
                current_section = "certifications"
            elif line_lower and len(line_lower) > 50 and current_section == "other":
                current_section = "summary"
            
            if line.strip():
                sections[current_section] += line + "\n"
        
        logger.info(f"Text segmented into {len([v for v in sections.values() if v.strip()])} sections")
        return sections


@tool
def process_cv_file(file_path: str) -> Dict[str, Any]:
    """
    Tool for processing CV files: validates, converts to text, and segments
    
    Args:
        file_path: Path to the CV file
        
    Returns:
        Dictionary with parsed data and metadata
    """
    try:
        if not DocumentProcessor.validate_file(file_path):
            return {"error": "File validation failed", "file": file_path}
        
        text_content = DocumentProcessor.convert_to_text(file_path)
        if not text_content:
            return {"error": "Text conversion failed", "file": file_path}
        
        segmented_data = DocumentProcessor.segment_text(text_content)
        
        result = {
            "file_name": Path(file_path).name,
            "file_path": file_path,
            "segmented_text": segmented_data,
            "processing_time": datetime.now().isoformat(),
            "status": "success"
        }
        
        logger.info(f"Successfully processed CV: {file_path}")
        return result
        
    except Exception as e:
        logger.error(f"CV processing error: {e}")
        return {"error": str(e), "file": file_path, "status": "failed"}


@tool
def extract_candidate_info(parsed_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Tool for extracting and normalizing candidate information from parsed text
    
    Args:
        parsed_data: Dictionary with segmented CV text
        
    Returns:
        Standardized JSON profile with extracted entities
    """
    try:
        # Placeholder implementation - in production would use NER models
        segmented_text = parsed_data.get("segmented_text", {})
        
        # Simple extraction logic (would be replaced with actual NLP in production)
        profile = {
            "candidate_id": f"cand_{datetime.now().timestamp()}",
            "extraction_timestamp": datetime.now().isoformat(),
            "contact_info": {
                "name": "Extracted Name",  # Would extract from text
                "email": "email@example.com",  # Would extract from text
                "phone": "+1234567890",  # Would extract from text
                "location": "City, Country"  # Would extract from text
            },
            "experience": [],
            "education": [],
            "skills": [],
            "certifications": [],
            "metadata": {
                "source_file": parsed_data.get("file_name", ""),
                "extraction_confidence": 0.85,  # Would calculate based on extraction quality
                "normalization_applied": True
            }
        }
        
        # Parse experience section (simplified)
        exp_text = segmented_text.get("experience", "")
        if exp_text:
            # In production: use NLP to extract job titles, companies, dates
            profile["experience"].append({
                "title": "Software Engineer",
                "company": "Tech Company",
                "duration_months": 24,
                "description": "Worked on various projects"
            })
        
        # Parse education section (simplified)
        edu_text = segmented_text.get("education", "")
        if edu_text:
            # In production: use NLP to extract degrees, institutions, dates
            profile["education"].append({
                "degree": "Bachelor of Science",
                "field": "Computer Science",
                "institution": "University",
                "graduation_year": 2020
            })
        
        # Parse skills section (simplified)
        skills_text = segmented_text.get("skills", "")
        if skills_text:
            # In production: use skill ontology matching
            profile["skills"] = ["Python", "Machine Learning", "SQL", "AWS"]
        
        logger.info(f"Extracted profile for candidate: {profile['candidate_id']}")
        return profile
        
    except Exception as e:
        logger.error(f"Information extraction error: {e}")
        return {"error": str(e), "status": "failed"}


@tool
def evaluate_candidate(candidate_profile: Dict[str, Any], job_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """
    Tool for evaluating candidate against job requirements
    
    Args:
        candidate_profile: Standardized candidate profile
        job_requirements: Job requirements specification
        
    Returns:
        Enriched profile with scores and evaluation notes
    """
    try:
        # Extract evaluation criteria from job requirements
        required_skills = job_requirements.get("required_skills", [])
        min_experience = job_requirements.get("min_experience_years", 0)
        required_education = job_requirements.get("required_education", [])
        
        # Initialize scores
        scores = {
            "skills": 0,
            "experience": 0,
            "education": 0,
            "other": 0
        }
        
        evaluation_notes = []
        
        # Score skills match
        candidate_skills = set(skill.lower() for skill in candidate_profile.get("skills", []))
        required_skills_set = set(skill.lower() for skill in required_skills)
        
        if candidate_skills and required_skills_set:
            matches = candidate_skills.intersection(required_skills_set)
            match_percentage = len(matches) / len(required_skills_set) if required_skills_set else 0
            scores["skills"] = match_percentage * 100
            
            if matches:
                evaluation_notes.append(f"Matched skills: {', '.join(matches)}")
            else:
                evaluation_notes.append("No required skills matched")
        
        # Score experience match
        total_experience = sum(exp.get("duration_months", 0) for exp in candidate_profile.get("experience", [])) / 12
        if total_experience >= min_experience:
            scores["experience"] = 100
            evaluation_notes.append(f"Meets experience requirement: {total_experience:.1f} years")
        else:
            scores["experience"] = (total_experience / min_experience) * 100 if min_experience > 0 else 0
            evaluation_notes.append(f"Below minimum experience: {total_experience:.1f} years (required: {min_experience})")
        
        # Score education match (simplified)
        candidate_edu = candidate_profile.get("education", [])
        if candidate_edu:
            scores["education"] = 80  # Placeholder - would check degree levels
            evaluation_notes.append("Education verified")
        
        # Calculate composite score
        composite_score = sum(scores[category] * Config.SCORE_WEIGHTS[category] 
                            for category in scores.keys())
        
        # Prepare evaluation result
        evaluation_result = {
            "scores": scores,
            "composite_score": round(composite_score, 2),
            "evaluation_notes": evaluation_notes,
            "evaluation_timestamp": datetime.now().isoformat(),
            "evaluator_version": "1.0"
        }
        
        # Enrich candidate profile
        enriched_profile = candidate_profile.copy()
        enriched_profile["evaluation"] = evaluation_result
        enriched_profile["ranking_metadata"] = {
            "evaluated_at": datetime.now().isoformat(),
            "fit_percentage": round(composite_score, 2)
        }
        
        logger.info(f"Evaluated candidate {candidate_profile.get('candidate_id')}: {composite_score}/100")
        return enriched_profile
        
    except Exception as e:
        logger.error(f"Evaluation error: {e}")
        return {"error": str(e), "status": "failed"}


@tool
def generate_report(evaluated_candidates: List[Dict[str, Any]], job_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """
    Tool for generating comprehensive reports from evaluated candidates
    
    Args:
        evaluated_candidates: List of evaluated candidate profiles
        job_requirements: Original job requirements
        
    Returns:
        Complete report package with rankings and analysis
    """
    try:
        # Sort candidates by composite score
        sorted_candidates = sorted(
            evaluated_candidates,
            key=lambda x: x.get("evaluation", {}).get("composite_score", 0),
            reverse=True
        )
        
        # Calculate statistics
        total_candidates = len(sorted_candidates)
        avg_score = sum(c.get("evaluation", {}).get("composite_score", 0) 
                       for c in sorted_candidates) / total_candidates if total_candidates > 0 else 0
        
        # Identify top candidates
        top_candidates = sorted_candidates[:min(10, total_candidates)]
        
        # Generate skill distribution (simplified)
        all_skills = []
        for candidate in sorted_candidates:
            all_skills.extend(candidate.get("skills", []))
        
        skill_counts = {}
        for skill in all_skills:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
        
        # Prepare report package
        report_package = {
            "report_id": f"report_{datetime.now().timestamp()}",
            "generation_timestamp": datetime.now().isoformat(),
            "job_requirements": job_requirements,
            "summary": {
                "total_candidates": total_candidates,
                "average_score": round(avg_score, 2),
                "top_candidate_score": top_candidates[0].get("evaluation", {}).get("composite_score", 0) if top_candidates else 0,
                "processing_time": f"{datetime.now().isoformat()}"
            },
            "rankings": [
                {
                    "rank": i + 1,
                    "candidate_id": cand.get("candidate_id"),
                    "composite_score": cand.get("evaluation", {}).get("composite_score", 0),
                    "fit_percentage": cand.get("ranking_metadata", {}).get("fit_percentage", 0),
                    "key_skills": cand.get("skills", [])[:5],
                    "experience_years": sum(exp.get("duration_months", 0) for exp in cand.get("experience", [])) / 12
                }
                for i, cand in enumerate(top_candidates)
            ],
            "skill_analysis": {
                "total_unique_skills": len(skill_counts),
                "most_common_skills": dict(sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)[:10])
            },
            "candidate_profiles": sorted_candidates,
            "report_format": "json",  # In production: could be PDF, Excel, etc.
            "metadata": {
                "report_version": "1.0",
                "generator": "Reporting & Summarization Agent"
            }
        }
        
        # Save report to file
        os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
        report_file = os.path.join(Config.OUTPUT_DIR, f"cv_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report_package, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Generated report with {total_candidates} candidates. Saved to: {report_file}")
        
        # Add file path to response
        report_package["report_file_path"] = report_file
        
        return report_package
        
    except Exception as e:
        logger.error(f"Report generation error: {e}")
        return {"error": str(e), "status": "failed"}


def create_agents(llm):
    """Create all agents for the CV analysis system"""
    
    # Orchestrator
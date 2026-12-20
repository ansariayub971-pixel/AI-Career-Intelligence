"""Backward-compatible wrapper around the main career matching engine."""
from src.career_engine import analyze_career

def calculate_skill_match(resume_text, job_description):
    result = analyze_career(resume_text, job_description)
    return result['skill_score'], set(result['matched_skills']), set(result['missing_skills'])

def calculate_final_score(resume_text, job_description):
    result = analyze_career(resume_text, job_description)
    return {'skill_score': result['skill_score'], 'semantic_score': result['semantic_score'],
            'final_score': result['final_score'], 'matched': result['matched_skills'],
            'missing': result['missing_skills']}

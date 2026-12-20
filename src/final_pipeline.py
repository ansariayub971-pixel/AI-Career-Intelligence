
from src.career_engine import analyze_career
from src.hybrid_matcher import hybrid_match
from src.skill_gap_intelligence import generate_skill_gap_report
from src.career_path_recommender import recommend_career_paths


def run_career_intelligence(
    resume_text,
    job_description,
    candidate_experience=None,
    required_experience=None,
    candidate_education=None,
    required_education=None
):
    # 1. Resume and job analysis
    career_result = analyze_career(
        resume_text,
        job_description
    )

    # 2. Hybrid matching
    hybrid_result = hybrid_match(
        resume_text,
        job_description,
        candidate_experience,
        required_experience,
        candidate_education,
        required_education
    )

    # 3. Skill gap roadmap
    skill_gap = generate_skill_gap_report(
        career_result
    )

    # 4. Career recommendations
    career_paths = recommend_career_paths(
        resume_text
    )

    return {
        "job_matching": hybrid_result,
        "skill_gap": skill_gap,
        "career_recommendations": career_paths,
        "explanation": {
            "components": hybrid_result["components"],
            "final_score": hybrid_result["final_score"],
            "matched_skills": career_result["matched_skills"],
            "missing_skills": career_result["missing_skills"]
        }
    }


from src.skill_extractor import extract_skills


# Starter career-role knowledge base
CAREER_ROLES = {
    "Data Analyst": {
        "required_skills": [
            "python",
            "sql",
            "excel",
            "power bi",
            "statistics"
        ],
        "description": "Analyzes data and creates business insights."
    },

    "Data Scientist": {
        "required_skills": [
            "python",
            "sql",
            "statistics",
            "machine learning",
            "pandas",
            "numpy"
        ],
        "description": "Uses statistics and machine learning to solve problems."
    },

    "AI/ML Engineer": {
        "required_skills": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "docker",
            "scikit-learn"
        ],
        "description": "Builds, trains and deploys machine learning systems."
    },

    "NLP Engineer": {
        "required_skills": [
            "python",
            "nlp",
            "transformers",
            "deep learning",
            "pytorch"
        ],
        "description": "Builds systems that understand and process human language."
    },

    "Data Engineer": {
        "required_skills": [
            "python",
            "sql",
            "spark",
            "airflow",
            "etl"
        ],
        "description": "Builds data pipelines and data infrastructure."
    }
}


def extract_candidate_skills(resume_text):
    """
    Extract canonical skills from resume text.
    """

    extracted = extract_skills(resume_text)

    return {
        item["skill"].strip().lower()
        for item in extracted
    }


def recommend_career_paths(resume_text, top_n=5):
    """
    Recommend career roles based on skill coverage.

    Score = matched required skills / total required skills * 100
    """

    candidate_skills = extract_candidate_skills(
        resume_text
    )

    recommendations = []

    for role, details in CAREER_ROLES.items():

        required = {
            skill.lower()
            for skill in details["required_skills"]
        }

        matched = candidate_skills.intersection(required)
        missing = required - candidate_skills

        if required:
            score = (
                len(matched) / len(required)
            ) * 100
        else:
            score = 0

        recommendations.append({
            "career_role": role,
            "description": details["description"],
            "match_score": round(score, 2),
            "matched_skills": sorted(matched),
            "missing_skills": sorted(missing),
            "total_required_skills": len(required)
        })

    # Rank roles from highest to lowest score
    recommendations.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return {
        "candidate_skills": sorted(candidate_skills),
        "recommended_roles": recommendations[:top_n]
    }

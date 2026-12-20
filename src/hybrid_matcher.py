
from src.career_engine import analyze_career


def calculate_experience_score(
    candidate_years,
    required_years
):
    if candidate_years is None or required_years is None:
        return None

    if required_years <= 0:
        return 100.0

    return round(
        min(candidate_years / required_years, 1.0) * 100,
        2
    )


def calculate_education_score(
    candidate_level,
    required_level
):
    levels = {
        "high_school": 1,
        "diploma": 2,
        "bachelor": 3,
        "master": 4,
        "phd": 5
    }

    if not candidate_level or not required_level:
        return None

    candidate = levels.get(candidate_level.lower())
    required = levels.get(required_level.lower())

    if candidate is None or required is None:
        return None

    return 100.0 if candidate >= required else 0.0


def hybrid_match(
    resume_text,
    job_description,
    candidate_experience=None,
    required_experience=None,
    candidate_education=None,
    required_education=None
):
    career = analyze_career(
        resume_text,
        job_description
    )

    components = {
        "skill": (career["skill_score"], 0.60),
        "semantic": (career["semantic_score"], 0.20),
        "experience": (
            calculate_experience_score(
                candidate_experience,
                required_experience
            ),
            0.15
        ),
        "education": (
            calculate_education_score(
                candidate_education,
                required_education
            ),
            0.05
        )
    }

    available = {
        name: (score, weight)
        for name, (score, weight) in components.items()
        if score is not None
    }

    total_weight = sum(
        weight for score, weight in available.values()
    )

    final_score = sum(
        score * weight
        for score, weight in available.values()
    ) / total_weight

    return {
        "final_score": round(final_score, 2),
        "components": {
            name: score
            for name, (score, weight) in available.items()
        },
        "matched_skills": career["matched_skills"],
        "missing_skills": career["missing_skills"],
        "scoring_note": (
            "Provisional weighted screening score, "
            "not a hiring probability."
        )
    }

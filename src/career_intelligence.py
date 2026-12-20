import json
from pathlib import Path


# ==========================================
# LOAD SKILL DEMAND DATA
# ==========================================

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "skill_demand.json"
)


with open(
    DATA_PATH,
    "r",
    encoding="utf-8"
) as file:

    SKILL_DATA = json.load(file)


# ==========================================
# NORMALIZE SKILL
# ==========================================

def normalize_skill(skill):

    return (
        skill
        .lower()
        .strip()
    )


# ==========================================
# GET SKILL INTELLIGENCE
# ==========================================

def get_skill_intelligence(
    missing_skills
):

    results = []


    for skill in missing_skills:

        normalized = normalize_skill(skill)

        info = SKILL_DATA.get(
            normalized
        )


        if info:

            results.append({

                "skill": skill,

                "demand": info["demand"],

                "category":
                    info["category"],

                "learning_level":
                    info["learning_level"]

            })

        else:

            # Unknown skill

            results.append({

                "skill": skill,

                "demand": 0,

                "category": "Other",

                "learning_level":
                    "Intermediate"

            })


    # Highest demand first

    results.sort(
        key=lambda x: x["demand"],
        reverse=True
    )


    return results

def calculate_career_readiness(
    final_match,
    skill_intelligence
):

    final_match = float(
        final_match
    )


    if not skill_intelligence:

        return {
            "score": round(
                final_match,
                1
            ),
            "level": "Job Ready"
        }


    average_demand = sum(
        item["demand"]
        for item in skill_intelligence
    ) / len(skill_intelligence)


    gap_penalty = (
        average_demand * 0.15
    )


    readiness = (
        final_match - gap_penalty
    )


    readiness = max(
        0,
        min(
            100,
            readiness
        )
    )


    if readiness >= 80:

        level = "Highly Job Ready"

    elif readiness >= 65:

        level = "Job Ready with Minor Gaps"

    elif readiness >= 45:

        level = "Needs Skill Development"

    else:

        level = "Early Career Stage"


    return {

        "score": round(
            readiness,
            1
        ),

        "level": level

    }
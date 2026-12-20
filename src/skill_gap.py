import json

from src.skill_extractor import extract_skills


def load_importance():

    with open(
        "data/skill_importance.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def analyze_skill_gaps(resume_text, job_description):

    resume_data = extract_skills(resume_text)
    job_data = extract_skills(job_description)

    resume_skills = {
        item["skill"]
        for item in resume_data
    }

    required_skills = {
        item["skill"]
        for item in job_data
    }

    missing_skills = required_skills - resume_skills

    importance = load_importance()

    gaps = []

    for skill in missing_skills:

        score = importance.get(skill, 5)

        if score >= 9:
            priority = "HIGH"

        elif score >= 6:
            priority = "MEDIUM"

        else:
            priority = "LOW"

        gaps.append({
            "skill": skill,
            "importance": score,
            "priority": priority
        })

    gaps.sort(
        key=lambda x: x["importance"],
        reverse=True
    )

    return gaps


if __name__ == "__main__":

    resume = """
    I have experience in Python, Pandas, NumPy,
    Machine Learning, Scikit-learn and SQL.
    """

    job_description = """
    We are looking for an AI/ML engineer with
    Python, Pandas, SQL, Scikit-learn,
    TensorFlow, Docker and AWS.
    """

    gaps = analyze_skill_gaps(
        resume,
        job_description
    )

    print("\n========== SKILL GAP ANALYSIS ==========\n")

    for gap in gaps:

        print(
            f"{gap['skill']} "
            f"| Importance: {gap['importance']}/10 "
            f"| Priority: {gap['priority']}"
        )
from src.skill_extractor import extract_skills


def calculate_match(resume_text, job_description):

    resume_skills_data = extract_skills(resume_text)
    job_skills_data = extract_skills(job_description)

    resume_skills = {
        item["skill"].lower()
        for item in resume_skills_data
    }

    job_skills = {
        item["skill"].lower()
        for item in job_skills_data
    }

    matched_skills = resume_skills.intersection(job_skills)
    missing_skills = job_skills - resume_skills

    if len(job_skills) > 0:
        match_score = (len(matched_skills) / len(job_skills)) * 100
    else:
        match_score = 0

    return {
        "score": round(match_score, 2),
        "matched": sorted(matched_skills),
        "missing": sorted(missing_skills)
    }


if __name__ == "__main__":

    resume = """
    I am a Python developer with experience in
    Pandas, NumPy, Machine Learning, Scikit-learn
    and SQL.
    """

    job_description = """
    We are looking for an AI/ML engineer with
    Python, Pandas, SQL, Scikit-learn,
    TensorFlow, Docker and AWS.
    """

    result = calculate_match(resume, job_description)

    print("\n========== JOB MATCH RESULT ==========\n")

    print(f"Match Score: {result['score']}%")

    print("\nMatched Skills:")

    for skill in result["matched"]:
        print(f"✓ {skill}")

    print("\nMissing Skills:")

    for skill in result["missing"]:
        print(f"✗ {skill}")
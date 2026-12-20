
def explain_match(career_result):
    """
    Explain the existing career engine's match score.

    Uses:
    - Skill weights
    - Matched skills
    - Missing skills
    - Skill score
    - TF-IDF text similarity
    """

    skill_score = float(career_result.get("skill_score", 0))
    text_score = float(career_result.get("semantic_score", 0))
    final_score = float(career_result.get("final_score", 0))

    matched_skills = set(
        career_result.get("matched_skills", [])
    )

    missing_skills = set(
        career_result.get("missing_skills", [])
    )

    weights = career_result.get("skill_weights", {})

    # Total importance of all required skills
    total_weight = sum(
        float(weight)
        for weight in weights.values()
    )

    explanations = []

    if total_weight > 0:

        # Calculate each skill's contribution
        for skill, weight in weights.items():

            weight = float(weight)

            # Percentage contribution to skill score
            possible_contribution = (
                weight / total_weight
            ) * 100

            # Its contribution to final score
            final_contribution = (
                possible_contribution * 0.85
            )

            if skill in matched_skills:

                explanations.append({
                    "skill": skill,
                    "status": "Matched",
                    "skill_score_contribution": round(
                        possible_contribution, 2
                    ),
                    "final_score_contribution": round(
                        final_contribution, 2
                    ),
                    "explanation": (
                        f"{skill} was found in the resume "
                        "and contributes positively."
                    )
                })

            elif skill in missing_skills:

                explanations.append({
                    "skill": skill,
                    "status": "Missing",
                    "skill_score_contribution": 0,
                    "potential_final_score": round(
                        final_contribution, 2
                    ),
                    "explanation": (
                        f"{skill} was not detected in the resume. "
                        "It represents an unearned skill contribution."
                    )
                })

    # Sort by importance, highest first
    explanations.sort(
        key=lambda item: (
            item.get("final_score_contribution", 0)
            if item["status"] == "Matched"
            else item.get("potential_final_score", 0)
        ),
        reverse=True
    )

    return {
        "final_score": final_score,
        "skill_score": skill_score,
        "text_similarity": text_score,

        "skill_component": round(
            skill_score * 0.85, 2
        ),

        "text_component": round(
            text_score * 0.15, 2
        ),

        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills),

        "skill_explanations": explanations,

        "summary": (
            f"The candidate achieved {final_score}% overall. "
            f"{len(matched_skills)} skills matched and "
            f"{len(missing_skills)} skills were missing."
        )
    }
"""Rank career paths by weighted skill coverage with transparent gap details."""
import json
from pathlib import Path
from src.skill_extractor import extract_skills

ROOT = Path(__file__).resolve().parent.parent

def load_roles():
    with (ROOT / "data" / "roles.json").open(encoding="utf-8") as f:
        return json.load(f)

def recommend_roles(resume_text):
    resume_skills = {x["skill"] for x in extract_skills(resume_text)}
    results = []
    for role, data in load_roles().items():
        required = set(data.get("skills", []))
        core = set(data.get("core_skills", data.get("skills", [])))
        preferred = set(data.get("preferred_skills", []))
        if not required:
            continue
        matched = resume_skills & required
        missing = required - resume_skills
        weights = {s: (2.0 if s in core else 1.0) for s in required}
        total = sum(weights.values())
        score = 100 * sum(weights[s] for s in matched) / total
        results.append({
            "role": role, "score": round(score, 2),
            "matched": sorted(matched), "missing": sorted(missing),
            "core_matched": sorted(resume_skills & core),
            "preferred_matched": sorted(resume_skills & preferred),
            "coverage": f"{len(matched)}/{len(required)} skills",
            "recommendation": "Strong fit" if score >= 75 else "Potential fit" if score >= 50 else "Build core skills first"
        })
    return sorted(results, key=lambda x: (x["score"], len(x["core_matched"])), reverse=True)

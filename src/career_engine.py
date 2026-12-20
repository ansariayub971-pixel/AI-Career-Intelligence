"""Explainable resume-to-job matching engine."""
import json
import re
from pathlib import Path
from src.skill_extractor import extract_skills
from src.semantic_matcher import calculate_similarity

ROOT = Path(__file__).resolve().parent.parent
IMPORTANCE_FILE = ROOT / "data" / "skill_importance.json"
MARKET_FILE = ROOT / "data" / "processed" / "skill_demand.csv"


def _load_importance():
    try:
        return json.loads(IMPORTANCE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}

def get_skills(text):
    return {x["skill"] for x in extract_skills(text)}

def _skill_weights(required_skills, job_text):
    """Must-have language raises a skill's weight; preferred skills remain relevant."""
    weights = {}
    text = str(job_text or "").lower()
    importance = _load_importance()
    for skill in required_skills:
        escaped = re.escape(skill.lower())
        positions = [m.start() for m in re.finditer(escaped, text)]
        context = text[max(0, positions[0]-100):positions[0]+len(skill)+100] if positions else text
        must = bool(re.search(r"\b(required|must have|must-have|mandatory|essential|minimum requirement)\b", context))
        preferred = bool(re.search(r"\b(preferred|nice to have|bonus|desirable)\b", context))
        base = float(importance.get(skill, 5))
        weights[skill] = max(1.0, base) * (1.5 if must else (0.65 if preferred else 1.0))
    return weights

def calculate_skill_match(resume_skills, required_skills, weights=None):
    if not required_skills:
        return 0.0
    weights = weights or {s: 1.0 for s in required_skills}
    total = sum(weights.get(s, 1.0) for s in required_skills)
    matched = resume_skills.intersection(required_skills)
    return round(100 * sum(weights.get(s, 1.0) for s in matched) / total, 2)

def analyze_career(resume_text, job_description):
    resume_skills = get_skills(resume_text)
    required_skills = get_skills(job_description)
    matched = resume_skills & required_skills
    missing = required_skills - resume_skills
    weights = _skill_weights(required_skills, job_description)
    skill_score = calculate_skill_match(resume_skills, required_skills, weights)
    semantic_score = calculate_similarity(resume_text, job_description)
    # Skill evidence is more reliable than whole-document text similarity.
    final_score = round(skill_score * 0.85 + semantic_score * 0.15, 2)
    market = {}
    try:
        import pandas as pd
        df = pd.read_csv(MARKET_FILE)
        if {"skill", "job_count", "demand_percentage"}.issubset(df.columns):
            market = {str(r.skill).lower(): {"market_demand": float(r.demand_percentage), "job_count": int(r.job_count)} for r in df.itertuples()}
    except Exception:
        pass
    recommendations = []
    for skill in missing:
        item = market.get(skill.lower(), {"market_demand": 0.0, "job_count": 0})
        recommendations.append({"skill": skill, **item, "importance": weights.get(skill, 1.0)})
    recommendations.sort(key=lambda x: (x["importance"], x["market_demand"]), reverse=True)
    return {
        "skill_score": skill_score,
        "semantic_score": semantic_score,
        "final_score": final_score,
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "skill_weights": weights,
        "recommendations": recommendations,
        "scoring_note": "85% weighted skill evidence + 15% TF-IDF text similarity. This is a screening aid, not a hiring probability."
    }

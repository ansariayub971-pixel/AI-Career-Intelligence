"""Compute job-posting skill demand from the cleaned local dataset."""
import pandas as pd
from pathlib import Path
from src.skill_extractor import extract_skills
ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / 'data' / 'processed' / 'ai_ml_jobs.csv'
OUTPUT_FILE = ROOT / 'data' / 'processed' / 'skill_demand.csv'

def analyze_skill_demand():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Missing {INPUT_FILE}. Run python -m src.clean_jobs first.")
    df = pd.read_csv(INPUT_FILE)
    text_col = 'full_text' if 'full_text' in df.columns else 'job_description'
    counts = {}
    for description in df[text_col].fillna('').astype(str):
        for item in {x['skill'] for x in extract_skills(description)}:
            counts[item] = counts.get(item, 0) + 1
    total = max(1, len(df))
    result = pd.DataFrame([{'skill': s, 'job_count': n, 'demand_percentage': round(n/total*100, 2)} for s,n in counts.items()])
    if not result.empty:
        result = result.sort_values(['demand_percentage','job_count'], ascending=False)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(OUTPUT_FILE, index=False)
    return result

if __name__ == '__main__':
    print(analyze_skill_demand().head(25).to_string(index=False))

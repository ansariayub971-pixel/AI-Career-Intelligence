"""Recommend individual job postings from the bundled, cleaned dataset."""
from pathlib import Path
import pandas as pd
from src.career_engine import analyze_career

ROOT = Path(__file__).resolve().parent.parent
JOBS_FILE = ROOT / 'data' / 'processed' / 'ai_ml_jobs.csv'

def recommend_jobs(resume_text, top_k=10):
    if not JOBS_FILE.exists():
        raise FileNotFoundError('Job dataset not found. Run: python -m src.clean_jobs')
    jobs = pd.read_csv(JOBS_FILE).fillna('')
    if jobs.empty:
        return []
    results = []
    # The source CSV is a broad employment dataset, not a clean AI/ML feed.
    # Filter on the title to avoid boilerplate mentions of AI/ML in unrelated ads.
    title_pattern = r'machine learning|\bai\b|artificial intelligence|data scientist|data science|data engineer|analytics engineer|nlp engineer|computer vision|research scientist|data analyst'
    jobs = jobs[jobs['job_title'].fillna('').str.contains(title_pattern, case=False, regex=True)]
    for _, row in jobs.iterrows():
        title = str(row.get('job_title', 'Untitled role')).strip()
        description = str(row.get('job_description', '')).strip()
        if not description:
            continue
        match = analyze_career(resume_text, f'{title}\n{description}')
        if len(match['matched_skills']) < 2 and match['skill_score'] < 25:
            continue
        results.append({
            'job_title': title,
            'company': str(row.get('company', row.get('company_name', 'Not provided'))),
            'location': str(row.get('location', 'Not provided')),
            'match_score': match['final_score'],
            'skill_match': match['skill_score'],
            'matched_skills': match['matched_skills'],
            'missing_skills': match['missing_skills'],
            'description_preview': description[:350]
        })
    results.sort(key=lambda x: (x['skill_match'], x['match_score']), reverse=True)
    return results[:max(1, min(int(top_k), 25))]

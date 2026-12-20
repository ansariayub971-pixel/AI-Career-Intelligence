"""Clean and filter the bundled job-posting dataset."""
import re
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / 'data' / 'raw' / 'job_postings_real.csv'
OUTPUT_FILE = ROOT / 'data' / 'processed' / 'ai_ml_jobs.csv'

def clean_dataset():
    df = pd.read_csv(INPUT_FILE)
    before = len(df)
    needed = {'job_title', 'job_description'}
    if not needed.issubset(df.columns):
        raise ValueError(f'Dataset must contain columns: {sorted(needed)}')
    df = df.dropna(subset=['job_title','job_description']).copy()
    df['job_title'] = df['job_title'].astype(str).str.strip()
    df['job_description'] = df['job_description'].astype(str).str.strip()
    df = df[(df.job_title != '') & (df.job_description != '')]
    df = df.drop_duplicates(subset=['job_title','job_description'])
    df['full_text'] = df['job_title'] + ' ' + df['job_description']
    pattern = r'machine learning|artificial intelligence|data scientist|machine learning engineer|ai engineer|deep learning|\bnlp\b|computer vision|data science'
    filtered = df[df.full_text.str.contains(pattern, case=False, regex=True, na=False)].copy()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    filtered.to_csv(OUTPUT_FILE, index=False)
    print(f'Input rows: {before:,} | Clean rows: {len(df):,} | AI/ML rows: {len(filtered):,}')
    print(f'Saved: {OUTPUT_FILE}')
    return filtered

if __name__ == '__main__':
    clean_dataset()

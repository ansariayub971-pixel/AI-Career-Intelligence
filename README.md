# AI Career Intelligence — improved job-fit ranking

A local resume-to-job matching app. It extracts skills from a PDF, compares them with a pasted job description, explains skill gaps, and ranks career paths.

## What changed
- Replaced whole-document embedding similarity as the main signal with **weighted skill evidence (85%) + TF-IDF text overlap (15%)**. The score is an explainable fit heuristic, not a hiring probability.
- Skills marked required/must-have receive higher weight; preferred/nice-to-have skills receive lower weight.
- Career paths use core skills at double weight compared with preferred skills, and show matched/missing skills and a plain-language fit label.
- Skill dictionary loads from an absolute project path, avoids short ambiguous aliases, and no longer requires a model download at server startup.
- Fixed broken `kill_extractor` import in market analysis and made dataset paths independent of the shell's current directory.
- Added PDF size and job-description validation; database location is stable.

## Run on Windows / Jupyter environment
Open a terminal in this folder:

```bash
python -m pip install -r requirements.txt
python -m src.clean_jobs
python -m src.market_analyzer
uvicorn app.backend.main:app --reload
```

Then open http://127.0.0.1:8000 and upload a text-based PDF resume. Paste the **full job description**, including requirements and preferred skills.

## How to interpret scores
- **Skill match:** weighted coverage of skills found in the job description.
- **Text similarity:** TF-IDF cosine similarity of resume and job text. This is supporting evidence only.
- **Final match:** 85% skill match + 15% text similarity.
- **Role recommendations:** weighted coverage of role-specific core and preferred skills.

A high score does not guarantee an interview. The current version does not reliably infer years of experience, seniority, work authorization, location/remote eligibility, salary fit, or whether a resume claim is true. Review those separately before applying. Scanned/image-only PDFs need OCR, which is not included yet.

## Data
The project includes a bundled job-posting CSV under `data/raw/`. Re-run the cleaning and market-analysis commands when the source data changes. Check the dataset's source, collection date, license, and geographic relevance before using it for production decisions; a historical/international dataset may not represent today's local vacancies.

## Suggested next accuracy upgrades
1. Add structured experience extraction (years, seniority, education) and hard filters for location/work mode/salary.
2. Evaluate against manually labelled resume-job pairs using precision@k, recall@k and NDCG; tune weights on a validation set rather than intuition.
3. Add OCR for scanned PDFs and robust section parsing.
4. Add a current, licensed job feed with posting date, location, salary and application URL.

## Individual job-posting recommendations
The API also exposes `POST /recommend-jobs` (multipart fields: `file` PDF and optional `top_k` from 1–25). It ranks matching postings from `data/processed/ai_ml_jobs.csv`. Because the bundled source is a small, historical and broad dataset, this is a demonstration feature—not a live vacancy search. The recommender filters by role titles to reduce false matches caused by generic boilerplate text.

## Validation performed
The updated matching modules were smoke-tested with a sample resume/job description, role ranking, individual-job ranking, and Python syntax compilation. The bundled dataset currently yields only a small number of title-relevant AI/data postings, so its demand percentages must not be interpreted as representative labour-market statistics.

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import pymupdf
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

from src.career_engine import analyze_career
from src.role_recommender import recommend_roles
from src.job_recommender import recommend_jobs

from src.career_intelligence import (
    get_skill_intelligence,
    calculate_career_readiness
)

from src.database import (
    initialize_database,
    save_analysis
)


# ==========================================
# FASTAPI APP
# ==========================================

app = FastAPI(
    title="AI Career Intelligence API",
    version="1.0"
)

initialize_database()


# ==========================================
# FRONTEND
# ==========================================

app.mount(
    "/static",
    StaticFiles(directory=str(ROOT / "app" / "frontend")),
    name="static"
)


@app.get("/")
def home():

    return FileResponse(
        str(ROOT / "app" / "frontend" / "index.html")
    )


# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_pdf_text(file_bytes):

    try:

        document = pymupdf.open(
            stream=file_bytes,
            filetype="pdf"
        )

        text = ""

        for page in document:

            text += page.get_text()

        document.close()

        return text

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=f"Could not read PDF: {str(e)}"
        )


# ==========================================
# RESUME ANALYSIS API
# ==========================================

@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # --------------------------------------
    # CHECK FILE
    # --------------------------------------

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="No file selected."
        )


    if not file.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )


    # --------------------------------------
    # READ UPLOADED PDF
    # --------------------------------------

    file_bytes = await file.read()

    if len(file_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="PDF must be 10 MB or smaller.")


    if not file_bytes:

        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty."
        )


    # --------------------------------------
    # EXTRACT RESUME TEXT
    # --------------------------------------

    resume_text = extract_pdf_text(
        file_bytes
    )


    if not resume_text.strip():

        raise HTTPException(
            status_code=400,
            detail=(
                "Could not extract text from this PDF. "
                "Please upload a text-based resume PDF."
            )
        )


    # --------------------------------------
    # CHECK JOB DESCRIPTION
    # --------------------------------------

    if len(job_description.strip()) < 80:

        raise HTTPException(
            status_code=400,
            detail="Please provide a complete job description (at least 80 characters) for reliable matching."
        )


    # --------------------------------------
    # AI CAREER ANALYSIS
    # --------------------------------------

    try:

        career_result = analyze_career(
            resume_text,
            job_description
        )

    except Exception as e:

        print(
            "Career analysis error:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Career analysis failed: {str(e)}"
        )


    # --------------------------------------
    # ROLE RECOMMENDATION
    # --------------------------------------

    try:

        role_results = recommend_roles(
            resume_text
        )

    except Exception as e:

        print(
            "Role recommendation error:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                f"Role recommendation failed: {str(e)}"
            )
        )


    # --------------------------------------
    # CAREER INTELLIGENCE
    # --------------------------------------

    try:

        skill_intelligence = get_skill_intelligence(
            career_result["missing_skills"]
        )

        career_readiness = calculate_career_readiness(
            career_result["final_score"],
            skill_intelligence
        )

    except Exception as e:

        print(
            "Career intelligence error:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                f"Career intelligence failed: {str(e)}"
            )
        )


    # --------------------------------------
    # SAVE ANALYSIS TO DATABASE
    # --------------------------------------

    try:

        analysis_id = save_analysis(

            filename=file.filename,

            job_description=job_description,

            skill_match=float(
                career_result["skill_score"]
            ),

            semantic_match=float(
                career_result["semantic_score"]
            ),

            final_match=float(
                career_result["final_score"]
            ),

            readiness_score=float(
                career_readiness["score"]
            ),

            readiness_level=
                career_readiness["level"],

            matched_skills=
                str(
                    career_result["matched_skills"]
                ),

            missing_skills=
                str(
                    career_result["missing_skills"]
                ),

            career_recommendations=
                str(role_results)
        )

    except Exception as e:

        print(
            "Database save error:",
            repr(e)
        )

        analysis_id = None


    # --------------------------------------
    # FINAL RESPONSE
    # --------------------------------------

    return {

        "analysis_id": analysis_id,

        "filename": file.filename,


        "resume": {

            "text_length":
                len(resume_text),

            "skills":
                career_result[
                    "resume_skills"
                ]

        },


        "job_analysis": {

            "skill_match": float(
                career_result[
                    "skill_score"
                ]
            ),

            "semantic_match": float(
                career_result[
                    "semantic_score"
                ]
            ),

            "final_match": float(
                career_result[
                    "final_score"
                ]
            ),

            "matched_skills":
                career_result[
                    "matched_skills"
                ],

            "missing_skills":
                career_result[
                    "missing_skills"
                ]

        },


        "career_recommendations":
            role_results,


        "career_intelligence": {

            "readiness_score": float(
                career_readiness[
                    "score"
                ]
            ),

            "readiness_level":
                career_readiness[
                    "level"
                ],

            "skill_demand":
                skill_intelligence

        }

    }

@app.post("/recommend-jobs")
async def recommend_jobs_api(file: UploadFile = File(...), top_k: int = Form(10)):
    """Rank bundled job postings against an uploaded PDF resume."""
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF resume.")
    if top_k < 1 or top_k > 25:
        raise HTTPException(status_code=400, detail="top_k must be between 1 and 25.")
    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded PDF is empty.")
    if len(file_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="PDF must be 10 MB or smaller.")
    resume_text = extract_pdf_text(file_bytes)
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="No readable text found in this PDF.")
    try:
        jobs = recommend_jobs(resume_text, top_k=top_k)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Job recommendation failed: {exc}")
    return {"count": len(jobs), "recommendations": jobs,
            "note": "Rankings are approximate skill-fit estimates, not hiring probabilities. Dataset freshness and location coverage may vary."}

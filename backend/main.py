# main.py
import os
import json
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import QuizDB, QuizOutput
from scraper import scrape_wikipedia
from llm_quiz_generator import generate_quiz
from datetime import datetime

# create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Quiz Generator")

# CORS - allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to your frontend origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/generate_quiz")
def generate_quiz_endpoint(payload: dict, db: Session = Depends(get_db)):
    url = payload.get("url")
    if not url:
        raise HTTPException(status_code=400, detail="Missing 'url' in request body.")

    try:
        title, article_text = scrape_wikipedia(url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Scrape error: {str(e)}")

    try:
        quiz_json = generate_quiz(article_text, url)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM error: {str(e)}")

    # store in DB
    quiz_record = QuizDB(
        url=url,
        title=title or quiz_json.get("title", ""),
        date_generated=datetime.utcnow(),
        scraped_content=article_text,
        full_quiz_data=json.dumps(quiz_json, ensure_ascii=False)
    )
    db.add(quiz_record)
    db.commit()
    db.refresh(quiz_record)

    # return quiz JSON
    return {"id": quiz_record.id, "quiz": quiz_json}

@app.get("/history")
def history(db: Session = Depends(get_db)):
    rows = db.query(QuizDB).order_by(QuizDB.date_generated.desc()).all()
    return [r.to_dict() for r in rows]

@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    record = db.query(QuizDB).filter(QuizDB.id == quiz_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Quiz not found")
    data = json.loads(record.full_quiz_data)
    return {"id": record.id, "url": record.url, "title": record.title, "date_generated": record.date_generated.isoformat(), "quiz": data}

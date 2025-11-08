from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.scraper import scrape_wikipedia
from app.llm_quiz_generator import generate_quiz
from app.database import SessionLocal, init_db, Quiz
import json

init_db()

app = FastAPI(title="DeepKlarity - LLM Wiki Quiz Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    url: str

@app.post("/generate_quiz")
def generate_quiz_endpoint(req: GenerateRequest):
    try:
        scraped = scrape_wikipedia(req.url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Scraping failed: {str(e)}")

    try:
        quiz_json = generate_quiz(scraped.get('title',''), scraped.get('content',''))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

    db = SessionLocal()
    try:
        record = Quiz(
            url=req.url,
            title=scraped.get('title'),
            scraped_content=scraped.get('content'),
            full_quiz_data=json.dumps(quiz_json)
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        quiz_json['id'] = record.id
        quiz_json['date_generated'] = record.date_generated.isoformat()
        return quiz_json
    finally:
        db.close()

@app.get("/history")
def history():
    db = SessionLocal()
    try:
        items = db.query(Quiz.id, Quiz.url, Quiz.title, Quiz.date_generated).order_by(Quiz.date_generated.desc()).all()
        result = []
        for id_, url, title, dt in items:
            result.append({"id": id_, "url": url, "title": title, "date_generated": dt.isoformat()})
        return result
    finally:
        db.close()

@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int):
    db = SessionLocal()
    try:
        record = db.query(Quiz).filter(Quiz.id == quiz_id).first()
        if not record:
            raise HTTPException(status_code=404, detail="Quiz not found")
        data = json.loads(record.full_quiz_data)
        data['id'] = record.id
        data['url'] = record.url
        data['title'] = record.title
        data['date_generated'] = record.date_generated.isoformat()
        return data
    finally:
        db.close()
from pydantic import BaseModel, HttpUrl
from typing import List, Dict, Optional
from datetime import datetime

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    answer: str
    difficulty: str
    explanation: str

class QuizOutput(BaseModel):
    id: Optional[int]
    url: HttpUrl
    title: Optional[str]
    summary: Optional[str]
    key_entities: Optional[Dict[str, List[str]]]
    sections: Optional[List[str]]
    quiz: List[QuizQuestion]
    related_topics: Optional[List[str]]
    date_generated: Optional[datetime]
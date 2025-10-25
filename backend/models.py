# models.py
from datetime import datetime
from pydantic import BaseModel, HttpUrl
from typing import List, Dict, Any, Optional

# Pydantic schema for the quiz structure coming from LLM
class QuestionItem(BaseModel):
    question: str
    choices: List[str]
    correct_choice_index: int
    explanation: Optional[str] = None
    difficulty: Optional[str] = None    # e.g., easy/medium/hard

class QuizOutput(BaseModel):
    title: str
    url: HttpUrl
    summary: str
    questions: List[QuestionItem]
    key_entities: Optional[List[str]] = []
    topics: Optional[List[str]] = []

# SQLAlchemy model for DB storage
from sqlalchemy import Column, Integer, String, DateTime, Text
from database import Base
import json

class QuizDB(Base):
    __tablename__ = "quizzes"
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String(1024), nullable=False)
    title = Column(String(512), nullable=True)
    date_generated = Column(DateTime, default=datetime.utcnow)
    scraped_content = Column(Text, nullable=True)
    full_quiz_data = Column(Text, nullable=False)  # JSON serialized string

    def to_dict(self):
        data = {
            "id": self.id,
            "url": self.url,
            "title": self.title,
            "date_generated": self.date_generated.isoformat(),
        }
        return data

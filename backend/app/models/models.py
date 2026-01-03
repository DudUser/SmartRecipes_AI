from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from datetime import datetime
from app.database.connection import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    ingredients = Column(Text)
    instructions = Column(Text)
    difficulty = Column(String(20))
    prep_time = Column(String(20))
    created_by_ai = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

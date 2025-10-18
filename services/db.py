
from __future__ import annotations
import os
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, Text, DateTime, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()

class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    user_input = Column(Text, nullable=False)
    ai_summary = Column(Text, nullable=True)
    sentiment = Column(String(32), nullable=True)
    source_ip = Column(String(64), nullable=True)

def init_db():
    Base.metadata.create_all(bind=engine)

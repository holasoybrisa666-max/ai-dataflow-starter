# services/models.py
from dotenv import load_dotenv
from sqlalchemy import create_engine, String, Text, DateTime, Integer, ForeignKey
from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from datetime import datetime
import os

# Load environment variables
load_dotenv()

# Create database engine
engine = create_engine(os.getenv("DATABASE_URL"))

# Define base model
Base = declarative_base()

# -------------------------------
# Tables
# -------------------------------

# Organizations / Clients
class Org(Base):
    __tablename__ = "orgs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    rules: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

# Knowledge Base Entries
class KBEntry(Base):
    __tablename__ = "kb_entries"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("orgs.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)
    tags: Mapped[str] = mapped_column(String(200), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

# Message Records
class Record(Base):
    __tablename__ = "records"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    org_id: Mapped[int] = mapped_column(Integer, ForeignKey("orgs.id", ondelete="SET NULL"))
    source: Mapped[str] = mapped_column(String(50), default="webform")
    raw_text: Mapped[str] = mapped_column(Text, nullable=False)
    ai_summary: Mapped[str] = mapped_column(Text)
    sentiment: Mapped[str] = mapped_column(String(20))
    category: Mapped[str] = mapped_column(String(50))
    keywords: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

# Optional: old conversation model (you can keep it if needed)
class Conversation(Base):
    __tablename__ = "conversations"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_input: Mapped[str] = mapped_column(Text)
    ai_response: Mapped[str] = mapped_column(Text)
    sentiment: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

# -------------------------------
# Create all tables
# -------------------------------
if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("✅ Tables created successfully.")

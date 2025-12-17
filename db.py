from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

engine = create_engine("sqlite:///council.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class CouncilDoc(Base):
    __tablename__ = "council_docs"
    id = Column(Integer, primary_key=True)
    role = Column(String)
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class FinalDecision(Base):
    __tablename__ = "final_decisions"
    id = Column(Integer, primary_key=True)
    content = Column(Text)
    confidence = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)

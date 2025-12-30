"""SQLAlchemy models for the HR Skills database."""

from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Date, DateTime,
    Boolean, Float, ForeignKey, create_engine
)
from sqlalchemy.orm import declarative_base, relationship
from src.config import DATABASE_URL

Base = declarative_base()


class Job(Base):
    """A job posting scraped from a job board."""

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    external_id = Column(String(255), unique=True, nullable=False)
    title = Column(String(500), nullable=False)
    company = Column(String(255), nullable=False)
    company_industry = Column(String(100))  # tech, healthcare, finance, hr_tech
    company_size = Column(String(50))  # startup, mid-market, enterprise
    location = Column(Text)  # Can be very long for remote jobs listing all states
    description = Column(Text)
    posted_date = Column(DateTime)  # Changed to DateTime to handle timestamps
    scraped_date = Column(DateTime, default=datetime.utcnow)
    source = Column(String(50))  # greenhouse, lever
    source_url = Column(String(1000))
    salary_min = Column(Integer)
    salary_max = Column(Integer)
    is_remote = Column(Boolean)
    role_level = Column(String(50))  # analyst, manager, director, vp

    # Relationships
    skills = relationship("JobSkill", back_populates="job")
    ai_mentions = relationship("AIMention", back_populates="job")

    def __repr__(self):
        return f"<Job {self.title} at {self.company}>"


class JobSkill(Base):
    """A skill extracted from a job posting."""

    __tablename__ = "job_skills"

    id = Column(Integer, primary_key=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    skill_name = Column(String(255), nullable=False)
    skill_category = Column(String(100))  # tool, technique, soft_skill, certification, ai
    extraction_method = Column(String(50))  # keyword, spacy, embedding
    confidence = Column(Float)

    # Relationships
    job = relationship("Job", back_populates="skills")

    def __repr__(self):
        return f"<JobSkill {self.skill_name}>"


class AIMention(Base):
    """An AI-related mention in a job posting (for trend tracking)."""

    __tablename__ = "ai_mentions"

    id = Column(Integer, primary_key=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    mention_type = Column(String(50))  # skill, tool, task, governance
    mention_text = Column(String(500))
    context = Column(Text)  # Surrounding text for context

    # Relationships
    job = relationship("Job", back_populates="ai_mentions")

    def __repr__(self):
        return f"<AIMention {self.mention_type}: {self.mention_text}>"


class SkillTaxonomy(Base):
    """Canonical skill names and their aliases."""

    __tablename__ = "skills_taxonomy"

    id = Column(Integer, primary_key=True)
    canonical_name = Column(String(255), unique=True, nullable=False)
    category = Column(String(100))
    # Note: aliases would be stored as JSON or in a separate table
    # For simplicity, we'll handle normalization in Python

    def __repr__(self):
        return f"<SkillTaxonomy {self.canonical_name}>"


def create_tables():
    """Create all tables in the database."""
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    print("Tables created successfully!")


if __name__ == "__main__":
    create_tables()

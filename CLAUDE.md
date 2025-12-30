# HR Skills Tracker - Project Context

## What This Project Is

A data pipeline that scrapes HR/People Analytics job postings, extracts skills using NLP, and produces analysis on how the field is evolving. Portfolio project for austinrose.io.

## Core Question

**How is the People Analytics field evolving?**

Focus areas:
- Tech stack shifts (Python/SQL vs Excel, AI/ML adoption)
- AI in People Analytics (skills, tools, governance)
- Role maturity and specialization
- Industry differences (Tech vs Healthcare vs Finance)

## User Context

- **Python level:** Beginner (but strong analytics background)
- **SQL level:** Intermediate
- **Goal:** Learn by reading and modifying code I write
- **Approach:** Build incrementally (simple → complex)

## Technical Decisions

| Decision | Choice |
|----------|--------|
| Storage | PostgreSQL (local) |
| Scraping | BeautifulSoup + requests |
| NLP | Keyword → spaCy → sentence-transformers |
| Visualization | Streamlit + Plotly |
| Industry tagging | Company API (Crunchbase or similar) |

## Project Structure

```
project-hr-skills/
├── CLAUDE.md           # This file
├── PROJECT.md          # Todo list and progress tracking
├── README.md           # Public-facing documentation
├── requirements.txt
├── .gitignore
├── .env.example
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── greenhouse.py
│   │   └── lever.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── models.py
│   └── extraction/
│       ├── __init__.py
│       ├── taxonomy.py
│       ├── keyword_extractor.py
│       ├── spacy_extractor.py
│       └── embedding_extractor.py
├── notebooks/
│   └── 01_exploration.ipynb
├── app/
│   ├── streamlit_app.py
│   └── pages/
└── data/
    └── .gitkeep
```

## Database Schema

```sql
-- Main job postings table
jobs (
    id SERIAL PRIMARY KEY,
    external_id VARCHAR UNIQUE,
    title VARCHAR NOT NULL,
    company VARCHAR NOT NULL,
    company_industry VARCHAR,
    company_size VARCHAR,
    location VARCHAR,
    description TEXT,
    posted_date DATE,
    scraped_date TIMESTAMP,
    source VARCHAR,
    source_url VARCHAR,
    salary_min INTEGER,
    salary_max INTEGER,
    is_remote BOOLEAN,
    role_level VARCHAR
)

-- Extracted skills
job_skills (
    id SERIAL PRIMARY KEY,
    job_id INTEGER REFERENCES jobs(id),
    skill_name VARCHAR,
    skill_category VARCHAR,
    extraction_method VARCHAR,
    confidence FLOAT
)

-- AI-specific tracking
ai_mentions (
    id SERIAL PRIMARY KEY,
    job_id INTEGER REFERENCES jobs(id),
    mention_type VARCHAR,
    mention_text VARCHAR,
    context TEXT
)
```

## Key Commands

```bash
# Set up environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt

# Run scrapers
python -m src.scrapers.greenhouse

# Run Streamlit dashboard
streamlit run app/streamlit_app.py
```

## Scraping Targets

**Greenhouse/Lever boards for these companies:**

| Industry | Companies |
|----------|-----------|
| Tech | Google, Meta, Stripe, Airbnb, Uber, Netflix, Spotify |
| Healthcare | UnitedHealth, CVS, Kaiser, Cigna, Optum |
| Finance | Goldman Sachs, JPMorgan, Citadel, Blackrock |
| HR Tech | Workday, Lattice, Rippling, Gusto, Deel |

## Current Phase

**Phase 1: Project Setup**
- Create project structure
- Set up PostgreSQL
- Build first Greenhouse scraper

## Notes for Claude

- User wants to learn Python - explain code decisions when helpful
- Build incrementally - get simple version working before adding complexity
- Focus on beginner-friendly patterns
- Add clear comments and docstrings
- Prioritize working code over perfect code

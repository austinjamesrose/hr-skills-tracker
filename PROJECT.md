# HR Skills Tracker

**Status:** Phase 2 - Data Collection (In Progress)
**Portfolio:** austinrose.io
**GitHub:** https://github.com/austinjamesrose/hr-skills-tracker

---

## Project Vision

Produce authoritative analysis on **how People Analytics is evolving** - with focus on AI adoption, industry differences, and skill progression by seniority.

### Core Question
**How is the People Analytics field evolving?**

### Key Claims to Make (Data-Backed)
- [ ] "X% of PA roles require Python"
- [ ] "AI mentions up Y% since 2023"
- [ ] "Tech companies require A, Finance requires B"
- [ ] "Directors need X vs Analysts need Y"

---

## Deliverables

| Deliverable | Status |
|-------------|--------|
| Streamlit Dashboard | Not started |
| Written Report | Not started |
| Shareable Data Cards | Not started |
| Jupyter Notebooks | Not started |
| GitHub Repository | **Created** |

---

## Progress Summary

### Phase 1: Project Setup ✅ COMPLETE

- [x] Create GitHub repository
- [x] Set up project structure
  - [x] `src/scrapers/` - Greenhouse + Lever scrapers
  - [x] `src/database/` - PostgreSQL models + connection
  - [x] `src/extraction/` - (placeholder)
  - [x] `notebooks/` - (placeholder)
  - [x] `app/` - (placeholder)
- [x] Create virtual environment
- [x] Install dependencies
- [x] Set up PostgreSQL database (4 tables: jobs, job_skills, ai_mentions, skills_taxonomy)
- [x] Build Greenhouse scraper
- [x] Test scraper - successfully scraped and stored jobs

### Phase 2: Expand Scraping + Company Diversity 🔄 IN PROGRESS

- [x] Add Lever job board scraper
- [x] Build list of 100+ diverse companies (111 companies across 17 industries)
- [x] Auto-tag role levels (analyst/manager/director/vp)
- [x] Create bulk scraping script with progress tracking
- [ ] Run full scrape with strict People Analytics filter
- [ ] Integrate company classification API (Crunchbase or similar)
- [ ] Begin historical data collection (Wayback Machine)

### Phase 3-7: Not Started

---

## Current Company Coverage

**111 companies across 17 industries:**

| Industry | Companies |
|----------|-----------|
| tech_large | 12 (Stripe, Airbnb, Reddit, Discord, Roblox, Spotify, Palantir...) |
| tech_growth | 12 (Figma, Airtable, Vercel, GitLab, Postman...) |
| fintech | 15 (Brex, Robinhood, Plaid, Nubank, Adyen...) |
| healthcare | 12 (Oscar, Modern Health, Zocdoc, Ro...) |
| data_infra | 9 (Databricks, Datadog, MongoDB, Fivetran...) |
| enterprise_saas | 9 (Klaviyo, Braze, Intercom, Okta...) |
| edtech | 7 (Coursera, Udemy, Duolingo...) |
| logistics | 6 (Flexport, Project44, Shippo...) |
| gaming_media | 5 (Epic Games, Unity, Vimeo...) |
| ecommerce_retail | 5 (Squarespace, Faire...) |
| hr_tech | 4 (Lattice, Gusto, Greenhouse...) |
| autonomous_vehicles | 4 (Waymo, Zoox, Nuro...) |
| travel | 3 (TripAdvisor, Skyscanner...) |
| climate_energy | 3 (Watershed, Sunnova...) |
| proptech | 2 (Opendoor, Knock) |
| security | 2 (Bitwarden, Root Insurance) |
| consulting | 1 (TCS) |

---

## Technical Stack

| Layer | Tool | Status |
|-------|------|--------|
| Language | Python 3.14 | ✅ |
| Web scraping | BeautifulSoup + requests | ✅ |
| Storage | PostgreSQL 16 | ✅ |
| NLP (simple) | regex + keyword matching | Not started |
| NLP (advanced) | spaCy + sentence-transformers | Not started |
| Analysis | pandas, jupyter | Installed |
| Visualization | Streamlit + Plotly | Installed |
| Automation | GitHub Actions | Not started |

---

## Database Schema

```sql
jobs (id, external_id, title, company, company_industry, company_size,
      location, description, posted_date, scraped_date, source,
      source_url, salary_min, salary_max, is_remote, role_level)

job_skills (id, job_id, skill_name, skill_category, extraction_method, confidence)

ai_mentions (id, job_id, mention_type, mention_text, context)

skills_taxonomy (id, canonical_name, category)
```

---

## Files Created

```
project-hr-skills/
├── CLAUDE.md                    # Context for Claude
├── PROJECT.md                   # This file - progress tracking
├── README.md                    # Public documentation
├── requirements.txt             # Python dependencies
├── .gitignore
├── .env                         # Local config (not in git)
├── .env.example                 # Config template
├── src/
│   ├── __init__.py
│   ├── config.py                # 111 companies, keywords
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py        # SQLAlchemy session
│   │   └── models.py            # Job, JobSkill, AIMention tables
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── base.py              # Base scraper with rate limiting
│   │   ├── greenhouse.py        # Greenhouse API scraper
│   │   ├── lever.py             # Lever API scraper
│   │   └── bulk_scrape.py       # Bulk collection script
│   └── extraction/
│       └── __init__.py
├── notebooks/
├── app/
│   └── pages/
└── data/
    └── .gitkeep
```

---

## Session Log

### Session 1 - Dec 29, 2024
**Duration:** ~2 hours

**Completed:**
1. Project planning and interview
   - Defined analytical goals (how PA field is evolving)
   - Identified target audience (job seekers, hiring managers, HR leaders)
   - Selected tech stack (Python, PostgreSQL, Streamlit)

2. Phase 1: Project Setup
   - Created GitHub repo: github.com/austinjamesrose/hr-skills-tracker
   - Set up project structure
   - Installed PostgreSQL 16 via Homebrew
   - Created database with 4 tables
   - Built and tested Greenhouse scraper

3. Phase 2: Data Collection (partial)
   - Built Lever scraper
   - Discovered 111 working companies across 17 industries
   - Created bulk scraping script
   - Initially collected 2,692 jobs from 18 companies
   - Expanded to 111 diverse companies for better coverage

**Left off:**
- Ready to run bulk scrape with strict People Analytics filtering
- Command: `python -m src.scrapers.bulk_scrape`

**Next session:**
1. Run full scrape on 111 companies with PA filter
2. Begin Phase 3: Skill Extraction
3. Build skill taxonomy
4. Tag jobs with extracted skills

---

## Quick Start (Next Session)

```bash
cd /Users/austin/playground/project-hr-skills
source venv/bin/activate

# Run the bulk scraper (strict PA filter)
python -m src.scrapers.bulk_scrape

# Or with --all flag to get ALL jobs (broader dataset)
python -m src.scrapers.bulk_scrape --all

# Check database
psql hr_skills -c "SELECT company_industry, COUNT(*) FROM jobs GROUP BY company_industry;"
```

# HR Skills Tracker

**Status:** Phase 1 - Project Setup
**Portfolio:** austinrose.io
**GitHub:** TBD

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
| GitHub Repository | Not started |

---

## Todo List

### Phase 1: Project Setup (Current)

- [ ] Create GitHub repository
- [ ] Set up project structure
  - [ ] `src/scrapers/`
  - [ ] `src/database/`
  - [ ] `src/extraction/`
  - [ ] `notebooks/`
  - [ ] `app/`
- [ ] Create virtual environment
- [ ] Install dependencies
- [ ] Set up PostgreSQL database
- [ ] Build first Greenhouse scraper
- [ ] Test on 1-2 companies
- [ ] Create first Jupyter notebook

### Phase 2: Expand Scraping + Company Enrichment

- [ ] Add Lever job board scraper
- [ ] Integrate company classification API (Crunchbase or similar)
- [ ] Auto-tag role levels (analyst/manager/director)
- [ ] Begin historical data collection (Wayback Machine)
- [ ] Collect 200+ jobs

### Phase 3: Skill Extraction Pipeline

- [ ] Build skill taxonomy (~100 skills)
- [ ] Keyword/regex extraction (baseline)
- [ ] Add spaCy NER for improved extraction
- [ ] Create AI-specific detection
- [ ] Tag all jobs with extracted skills

### Phase 4: Advanced NLP

- [ ] Add sentence-transformers for embeddings
- [ ] Discover unanticipated skills
- [ ] Build hybrid extraction pipeline
- [ ] Normalize skills to canonical names

### Phase 5: Analysis & Insights

- [ ] Skill frequency by role level and industry
- [ ] AI trend analysis (mentions over time)
- [ ] Industry skill profiles
- [ ] Role progression map
- [ ] Tool/platform market share

### Phase 6: Dashboard & Report

- [ ] Build Skill Rankings page
- [ ] Build AI Tracker page
- [ ] Build Industry Profiles page
- [ ] Build Career Ladder page
- [ ] Write narrative report
- [ ] Create audience-specific recommendations

### Phase 7: Polish & Launch

- [ ] Deploy Streamlit to cloud
- [ ] Create shareable data cards
- [ ] Link from austinrose.io
- [ ] Set up automated weekly collection

---

## Technical Stack

| Layer | Tool |
|-------|------|
| Language | Python 3.11+ |
| Web scraping | BeautifulSoup + requests |
| Storage | PostgreSQL |
| NLP (simple) | regex + keyword matching |
| NLP (advanced) | spaCy + sentence-transformers |
| Analysis | pandas, jupyter |
| Visualization | Streamlit + Plotly |
| Automation | GitHub Actions |

---

## Data Targets

### Industries
- Tech (Google, Meta, Stripe, Airbnb, Uber, Netflix, Spotify)
- Healthcare (UnitedHealth, CVS, Kaiser, Cigna, Optum)
- Financial Services (Goldman Sachs, JPMorgan, Citadel, Blackrock)
- HR Tech (Workday, Lattice, Rippling, Gusto, Deel)

### Role Levels
- Analyst
- Manager
- Director
- VP

---

## Success Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Job postings | 500+ | 0 |
| Industries covered | 3 | 0 |
| Role levels | 3+ | 0 |
| Skills identified | 50+ | 0 |
| Extraction accuracy | 80%+ | TBD |
| Shareable data cards | 5+ | 0 |

---

## Session Log

### Session 1 - Project Planning
**Date:** 2025-01-XX
**Completed:**
- Defined project vision and analytical goals
- Identified target audience (job seekers, hiring managers, HR leaders, executives)
- Selected technical stack
- Created project plan

**Next:**
- Create GitHub repo
- Set up project structure
- Install dependencies

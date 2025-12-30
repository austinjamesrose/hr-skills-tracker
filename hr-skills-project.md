# HR Job Skills Tracker

## Portfolio Project Plan

---

## Project Overview

**Goal:** Build a data pipeline that collects HR/People Analytics job postings, extracts skill requirements using text analysis, and visualizes emerging trends in the field—demonstrating web scraping (or API usage), NLP fundamentals, and domain expertise.

**Portfolio Showcase:** An interactive dashboard on austinrose.io showing the current state of HR skills demand, plus a written analysis of key findings.

---

## Success Criteria

1. Collect 500+ job postings across multiple sources
2. Build a reliable skill extraction process that identifies 50+ distinct skills
3. Clean, documented codebase in a public GitHub repository
4. Interactive visualization showing skill trends and patterns
5. Written case study with 3-5 actionable insights about the HR job market

---

## Phase Breakdown

### Phase 1: Research & Data Strategy

*Estimated time: 1 week*

| Task | Description |
|------|-------------|
| Evaluate data sources | Test Adzuna API, SerpAPI, and 2-3 job boards for accessibility and data quality |
| Define target roles | List job titles to search (People Analytics, HR Analyst, HRIS, Compensation Analyst, etc.) |
| Understand legal/ethical boundaries | Review terms of service; prefer APIs over scraping where possible |
| Choose primary data source | Select 1-2 sources based on data richness and ease of access |

**Milestone:** Clear data strategy documented; API keys obtained.

---

### Phase 2: Data Collection Pipeline

*Estimated time: 1-2 weeks*

| Task | Description |
|------|-------------|
| Set up project repository | GitHub repo with proper structure, README, .gitignore, virtual environment |
| Build collection script | Python script to pull job postings via API or scraping |
| Design database schema | Store posting ID, title, company, location, description, date collected, source |
| Handle deduplication | Prevent storing the same job multiple times |
| Schedule regular collection | Run daily or weekly to capture new postings |

**Milestone:** Data flowing into your database; 100+ postings collected.

---

### Phase 3: Skill Extraction & NLP

*Estimated time: 2 weeks*

| Task | Description |
|------|-------------|
| Build skill taxonomy | Create a list of skills to look for (tools, techniques, soft skills, certifications) |
| Implement keyword matching | Start simple—regex or keyword search for known skills |
| Explore NLP approaches | Test spaCy or simple TF-IDF to find skills you didn't anticipate |
| Normalize skill names | Map variations (e.g., "Tableau," "Tableau Desktop," "Tableau Server" → "Tableau") |
| Validate extraction | Manually review a sample to check accuracy |

**Milestone:** Each job posting tagged with extracted skills.

---

### Phase 4: Analysis & Insights

*Estimated time: 1-2 weeks*

| Task | Description |
|------|-------------|
| Skill frequency analysis | Rank skills by how often they appear |
| Role-level segmentation | Compare skill requirements: Analyst vs. Manager vs. Director |
| Tool/platform analysis | Which HRIS, BI tools, and languages dominate? |
| Trend analysis (if time permits) | Track changes over collection period |
| Correlation analysis | What skills tend to appear together? |

**Milestone:** Jupyter notebook with clear, compelling insights.

---

### Phase 5: Visualization & Presentation

*Estimated time: 2 weeks*

| Task | Description |
|------|-------------|
| Choose framework | Streamlit for interactivity or static charts for simplicity |
| Build dashboard | Skill rankings, filters by role/location, trend charts |
| Design for portfolio | Clean UI, your branding, mobile-friendly |
| Deploy | Host on Streamlit Cloud or embed charts on austinrose.io |

**Milestone:** Live, public-facing project anyone can interact with.

---

### Phase 6: Documentation & Case Study

*Estimated time: 1 week*

| Task | Description |
|------|-------------|
| Polish GitHub README | Clear explanation, screenshots, setup instructions |
| Write case study | Blog-style post: motivation, methodology, key findings, career implications |
| LinkedIn post | Share insights with your network (great visibility for your work) |

**Milestone:** Complete, portfolio-ready project with compelling narrative.

---

## Technical Stack

| Layer | Tool | Why |
|-------|------|-----|
| Language | Python | Your learning focus, industry standard |
| Data collection | requests + BeautifulSoup or API client | Flexible for scraping or API calls |
| Storage | SQLite or BigQuery | Start simple; BigQuery if you want cloud scale |
| NLP/Text processing | spaCy, regex, pandas string methods | Industry-standard NLP library with gentle learning curve |
| Analysis | pandas, jupyter | Standard data analysis workflow |
| Visualization | Streamlit or Plotly | Interactive, portfolio-ready output |
| Scheduling | GitHub Actions | Free, reliable |
| Version control | GitHub | Public repo for portfolio visibility |

---

## Skill Taxonomy (Starter List)

Use this as a starting point for skill extraction. Expand as you discover new terms in the data.

### Technical Tools

**HRIS / HCM Platforms:**
- Workday
- SAP SuccessFactors
- Oracle HCM
- ADP
- UKG (Ultimate Kronos Group)
- BambooHR
- Ceridian Dayforce

**Business Intelligence / Visualization:**
- Tableau
- Power BI
- Looker
- Qlik
- Sigma
- ThoughtSpot

**Programming Languages:**
- Python
- R
- SQL

**Spreadsheets:**
- Excel (including advanced: VBA, Power Query, pivot tables)
- Google Sheets

**Statistical Software:**
- SPSS
- SAS
- Stata

**Other Technical:**
- Visier
- One Model
- Crunchr
- Qualtrics
- Glint
- Culture Amp

### Techniques & Methods

- Data analysis
- Statistical analysis
- Predictive modeling / predictive analytics
- Machine learning
- NLP / natural language processing
- Survey design
- Psychometrics
- Compensation analysis
- Workforce planning
- Headcount planning
- Succession planning
- DEI analytics / diversity analytics
- Sentiment analysis
- Regression analysis
- A/B testing

### Soft Skills & Competencies

- Stakeholder management
- Data storytelling
- Communication
- Presentation skills
- Consulting
- Project management
- Strategic thinking
- Business acumen
- Collaboration

### Certifications

- SHRM-CP / SHRM-SCP
- PHR / SPHR
- Workday certifications
- Tableau certifications
- Google Analytics
- Certified Analytics Professional (CAP)

---

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Data source blocks scraping | Use APIs where possible; rotate user agents; respect rate limits |
| Skill extraction misses context | Validate with manual review; iterate on taxonomy |
| Not enough postings | Broaden job titles; add more sources |
| Scope creep into full NLP project | Keep extraction simple; advanced NLP is a stretch goal |
| Legal/ToS concerns | Prefer official APIs; don't scrape sites that prohibit it |

---

## Timeline

Assuming a few hours per week of focused work:

| Weeks | Phase |
|-------|-------|
| 1 | Phase 1: Research & Data Strategy |
| 2-3 | Phase 2: Data Collection Pipeline |
| 4-5 | Phase 3: Skill Extraction & NLP |
| 6-7 | Phase 4: Analysis & Insights |
| 8-9 | Phase 5: Visualization & Presentation |
| 10 | Phase 6: Documentation & Case Study |

**Total: ~10 weeks to a polished, portfolio-ready project.**

---

## Data Sources to Evaluate

### APIs (Preferred)

| Source | Notes |
|--------|-------|
| **Adzuna API** | Free tier available; good coverage; clean data |
| **The Muse API** | Free; focuses on tech/startup jobs |
| **SerpAPI (Google Jobs)** | Paid but aggregates from many sources |
| **USAJobs API** | Free; government HR roles |

### Scraping Targets (Use Carefully)

| Source | Notes |
|--------|-------|
| **Greenhouse job boards** | Many companies use Greenhouse; public pages |
| **Lever job boards** | Similar to Greenhouse |
| **RemoteOK** | Scrape-friendly; remote-focused |
| **Wellfound (AngelList)** | Startup jobs; decent HR postings |

### Not Recommended

| Source | Why |
|--------|-----|
| LinkedIn | Heavily protected; legal risk |
| Indeed | Aggressive anti-scraping; restrictive API |
| Glassdoor | Protected; requires login |

---

## Target Job Titles

Use these search terms to find relevant postings:

**Core People Analytics:**
- People Analytics
- HR Analytics
- Workforce Analytics
- People Data
- HR Data Analyst
- People Insights

**Related Roles:**
- HRIS Analyst
- Compensation Analyst
- HR Reporting
- Talent Analytics
- HR Business Intelligence
- People Operations Analyst

**Senior Roles:**
- People Analytics Manager
- Director of People Analytics
- Head of People Analytics
- VP People Analytics

---

## Potential Insights to Explore

1. **What % of People Analytics roles require Python? SQL? Tableau?**
2. **Is "AI" or "machine learning" appearing more in recent postings?**
3. **Do senior roles emphasize different skills than analyst roles?**
4. **Which HRIS platforms are most in-demand?**
5. **Are "soft skills" like storytelling mentioned as often as technical skills?**
6. **How do skill requirements vary by industry or company size?**
7. **What certifications (if any) are actually requested?**

---

## Why This Project Matters for Your Portfolio

1. **Domain expertise** – Shows you understand the HR/People Analytics landscape deeply
2. **Technical breadth** – Demonstrates web scraping/APIs, NLP, data analysis, visualization
3. **Career relevance** – Produces insights you can immediately use for your own skill development
4. **Thought leadership** – The write-up positions you as someone tracking industry trends
5. **Networking potential** – Sharing findings on LinkedIn can spark conversations and visibility

---

## Resources

- **Adzuna API Documentation:** https://developer.adzuna.com/
- **spaCy Documentation:** https://spacy.io/
- **BeautifulSoup Documentation:** https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- **Streamlit Documentation:** https://docs.streamlit.io

---

## Getting Started

1. Create a new GitHub repository for this project
2. Clone it locally and set up your Python virtual environment
3. Start with Phase 1: Research which data sources will work best
4. Test a few API calls to see what data you get back
5. Use this document as your guide—check off tasks as you complete them

Good luck! This project will teach you a ton and give you genuinely useful career insights. 🎯

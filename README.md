# HR Skills Tracker

Analyzing how the People Analytics field is evolving through job posting data.

## Project Overview

This project scrapes HR/People Analytics job postings, extracts skill requirements using NLP, and produces insights on:

- **Tech stack shifts** - Is Python replacing Excel? How is AI/ML adoption growing?
- **Industry differences** - How do Tech vs Healthcare vs Finance requirements differ?
- **Role progression** - What skills separate Analysts from Directors?
- **AI in HR** - Which AI tools and skills are appearing in job postings?

## Deliverables

- **Interactive Dashboard** - Explore skill trends by role, industry, and time
- **Written Report** - Narrative analysis of what the trends mean
- **Data Cards** - Shareable stats for LinkedIn

## Tech Stack

| Layer | Tool |
|-------|------|
| Web Scraping | BeautifulSoup, requests |
| Storage | PostgreSQL |
| NLP | spaCy, sentence-transformers |
| Analysis | pandas, Jupyter |
| Visualization | Streamlit, Plotly |

## Setup

```bash
# Clone the repo
git clone https://github.com/austinjamesrose/hr-skills-tracker.git
cd hr-skills-tracker

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
# Edit .env with your database credentials

# Set up database
python -m src.database.models
```

## Project Status

🚧 **In Development** - Phase 1: Data Collection

## Author

Austin Rose - [austinrose.io](https://austinrose.io)

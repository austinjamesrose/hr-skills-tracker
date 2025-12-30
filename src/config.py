"""Configuration settings for the HR Skills Tracker."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

# Database settings
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost:5432/hr_skills"
)

# Scraping settings
REQUEST_DELAY_SECONDS = float(os.getenv("REQUEST_DELAY_SECONDS", "2"))
USER_AGENT = os.getenv(
    "USER_AGENT",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
)

# Verified target companies (tested and working as of Dec 2024)
TARGET_COMPANIES = {
    "tech": [
        {"name": "Figma", "greenhouse": "figma"},
        {"name": "Airtable", "greenhouse": "airtable"},
        {"name": "Databricks", "greenhouse": "databricks"},
        {"name": "Datadog", "greenhouse": "datadog"},
        {"name": "MongoDB", "greenhouse": "mongodb"},
        {"name": "Elastic", "greenhouse": "elastic"},
        {"name": "Palantir", "lever": "palantir"},
    ],
    "hr_tech": [
        {"name": "Lattice", "greenhouse": "lattice"},
        {"name": "Gusto", "greenhouse": "gusto"},
        {"name": "Remote", "greenhouse": "remote"},
    ],
    "finance": [
        {"name": "Brex", "greenhouse": "brex"},
        {"name": "Mercury", "greenhouse": "mercury"},
        {"name": "Robinhood", "greenhouse": "robinhood"},
        {"name": "SoFi", "greenhouse": "sofi"},
        {"name": "Chime", "greenhouse": "chime"},
        {"name": "Plaid", "lever": "plaid"},
    ],
    "healthcare": [
        {"name": "Modern Health", "greenhouse": "modernhealth"},
        {"name": "Cerebral", "greenhouse": "cerebral"},
    ],
}

# Expanded job title keywords for People Analytics and related roles
# Broadened to catch more relevant positions
JOB_TITLE_KEYWORDS = [
    # Core People Analytics
    "people analytics",
    "hr analytics",
    "workforce analytics",
    "people data",
    "hr data",
    "people insights",
    "talent analytics",

    # HRIS & Systems
    "hris",
    "workday",
    "human resources information",

    # Compensation & Benefits
    "compensation analyst",
    "compensation manager",
    "total rewards",
    "benefits analyst",

    # People Operations
    "people operations",
    "people ops",
    "hr operations",

    # Talent & Recruiting Analytics
    "talent acquisition analyst",
    "recruiting analyst",
    "recruiting operations",

    # Broader HR Data Roles
    "hr reporting",
    "people reporting",
    "workforce planning",
    "headcount",

    # Senior/Leadership
    "head of people",
    "vp people",
    "chief people",
    "people strategy",
]

# Additional keywords to search in job descriptions (not just titles)
DESCRIPTION_KEYWORDS = [
    # Technical Skills
    "python", "sql", "tableau", "power bi", "looker",
    "workday", "successfactors", "adp", "bamboohr",

    # Analytics Concepts
    "people analytics", "workforce analytics", "hr metrics",
    "employee engagement", "attrition", "retention analysis",
    "headcount planning", "workforce planning",

    # AI/ML in HR
    "machine learning", "predictive analytics", "nlp",
    "chatgpt", "ai", "automation",
]

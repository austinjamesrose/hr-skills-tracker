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

# Target companies organized by industry
# These use Greenhouse or Lever job boards
TARGET_COMPANIES = {
    "tech": [
        {"name": "Stripe", "greenhouse": "stripe"},
        {"name": "Airbnb", "greenhouse": "airbnb"},
        {"name": "Spotify", "greenhouse": "spotify"},
        {"name": "Netflix", "lever": "netflix"},
    ],
    "healthcare": [
        {"name": "Oscar Health", "greenhouse": "oscar-health"},
        {"name": "Devoted Health", "greenhouse": "devoted"},
    ],
    "finance": [
        {"name": "Citadel", "greenhouse": "citadel"},
        {"name": "Two Sigma", "greenhouse": "twosigma"},
    ],
    "hr_tech": [
        {"name": "Lattice", "greenhouse": "lattice"},
        {"name": "Rippling", "greenhouse": "rippling"},
        {"name": "Gusto", "greenhouse": "gusto"},
        {"name": "Deel", "greenhouse": "deel"},
    ],
}

# Job title keywords to search for
JOB_TITLE_KEYWORDS = [
    "people analytics",
    "hr analytics",
    "workforce analytics",
    "people data",
    "hr data",
    "people insights",
    "hris",
    "compensation analyst",
    "talent analytics",
    "people operations",
]

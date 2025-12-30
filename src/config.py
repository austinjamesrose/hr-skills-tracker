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
REQUEST_DELAY_SECONDS = float(os.getenv("REQUEST_DELAY_SECONDS", "1"))
USER_AGENT = os.getenv(
    "USER_AGENT",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
)

# 100+ verified target companies across diverse industries
TARGET_COMPANIES = {
    "tech_large": [
        {"name": "Stripe", "greenhouse": "stripe"},
        {"name": "Airbnb", "greenhouse": "airbnb"},
        {"name": "Lyft", "greenhouse": "lyft"},
        {"name": "Instacart", "greenhouse": "instacart"},
        {"name": "Block", "greenhouse": "block"},
        {"name": "Twitch", "greenhouse": "twitch"},
        {"name": "Reddit", "greenhouse": "reddit"},
        {"name": "Pinterest", "greenhouse": "pinterest"},
        {"name": "Discord", "greenhouse": "discord"},
        {"name": "Roblox", "greenhouse": "roblox"},
        {"name": "Spotify", "lever": "spotify"},
        {"name": "Palantir", "lever": "palantir"},
    ],
    "tech_growth": [
        {"name": "Figma", "greenhouse": "figma"},
        {"name": "Airtable", "greenhouse": "airtable"},
        {"name": "Webflow", "greenhouse": "webflow"},
        {"name": "Retool", "greenhouse": "retool"},
        {"name": "Superblocks", "greenhouse": "superblocks"},
        {"name": "Vercel", "greenhouse": "vercel"},
        {"name": "Netlify", "greenhouse": "netlify"},
        {"name": "GitLab", "greenhouse": "gitlab"},
        {"name": "Postman", "greenhouse": "postman"},
        {"name": "StackBlitz", "greenhouse": "stackblitz"},
        {"name": "CircleCI", "greenhouse": "circleci"},
        {"name": "Buildkite", "greenhouse": "buildkite"},
    ],
    "data_infra": [
        {"name": "Databricks", "greenhouse": "databricks"},
        {"name": "Datadog", "greenhouse": "datadog"},
        {"name": "MongoDB", "greenhouse": "mongodb"},
        {"name": "Elastic", "greenhouse": "elastic"},
        {"name": "Fivetran", "greenhouse": "fivetran"},
        {"name": "Amplitude", "greenhouse": "amplitude"},
        {"name": "Mixpanel", "greenhouse": "mixpanel"},
        {"name": "Labelbox", "greenhouse": "labelbox"},
        {"name": "Snowplow", "lever": "snowplow"},
    ],
    "fintech": [
        {"name": "Brex", "greenhouse": "brex"},
        {"name": "Mercury", "greenhouse": "mercury"},
        {"name": "Robinhood", "greenhouse": "robinhood"},
        {"name": "SoFi", "greenhouse": "sofi"},
        {"name": "Chime", "greenhouse": "chime"},
        {"name": "Plaid", "lever": "plaid"},
        {"name": "Lithic", "greenhouse": "lithic"},
        {"name": "Marqeta", "greenhouse": "marqeta"},
        {"name": "Public", "greenhouse": "public"},
        {"name": "Nubank", "greenhouse": "nubank"},
        {"name": "N26", "greenhouse": "n26"},
        {"name": "Monzo", "greenhouse": "monzo"},
        {"name": "Adyen", "greenhouse": "adyen"},
        {"name": "Payoneer", "greenhouse": "payoneer"},
        {"name": "Affirm", "greenhouse": "affirm"},
    ],
    "hr_tech": [
        {"name": "Lattice", "greenhouse": "lattice"},
        {"name": "Gusto", "greenhouse": "gusto"},
        {"name": "Remote", "greenhouse": "remote"},
        {"name": "Greenhouse", "greenhouse": "greenhouse"},
    ],
    "healthcare": [
        {"name": "Oscar Health", "greenhouse": "oscar"},
        {"name": "Modern Health", "greenhouse": "modernhealth"},
        {"name": "Cerebral", "greenhouse": "cerebral"},
        {"name": "Tia", "greenhouse": "tia"},
        {"name": "Maven", "greenhouse": "maven"},
        {"name": "Carbon Health", "greenhouse": "carbon"},
        {"name": "Forward", "greenhouse": "forward"},
        {"name": "Ro", "lever": "ro"},
        {"name": "Doximity", "greenhouse": "doximity"},
        {"name": "Zocdoc", "greenhouse": "zocdoc"},
        {"name": "Amwell", "greenhouse": "amwell"},
        {"name": "Aledade", "lever": "aledade"},
    ],
    "ecommerce_retail": [
        {"name": "Squarespace", "greenhouse": "squarespace"},
        {"name": "VTEX", "greenhouse": "vtex"},
        {"name": "Commercetools", "greenhouse": "commercetools"},
        {"name": "Faire", "greenhouse": "faire"},
        {"name": "Sothebys", "greenhouse": "sothebys"},
    ],
    "enterprise_saas": [
        {"name": "Klaviyo", "greenhouse": "klaviyo"},
        {"name": "Braze", "greenhouse": "braze"},
        {"name": "Iterable", "greenhouse": "iterable"},
        {"name": "Intercom", "greenhouse": "intercom"},
        {"name": "Okta", "greenhouse": "okta"},
        {"name": "Hootsuite", "greenhouse": "hootsuite"},
        {"name": "Sprout Social", "greenhouse": "sproutsocial"},
        {"name": "Later", "greenhouse": "later"},
        {"name": "Forethought", "greenhouse": "forethought"},
    ],
    "edtech": [
        {"name": "Coursera", "greenhouse": "coursera"},
        {"name": "Udemy", "greenhouse": "udemy"},
        {"name": "Udacity", "greenhouse": "udacity"},
        {"name": "Duolingo", "greenhouse": "duolingo"},
        {"name": "Babbel", "greenhouse": "babbel"},
        {"name": "Masterclass", "greenhouse": "masterclass"},
        {"name": "Skillshare", "lever": "skillshare"},
    ],
    "proptech": [
        {"name": "Opendoor", "greenhouse": "opendoor"},
        {"name": "Knock", "greenhouse": "knock"},
    ],
    "logistics": [
        {"name": "Flexport", "greenhouse": "flexport"},
        {"name": "Project44", "greenhouse": "project44"},
        {"name": "FourKites", "greenhouse": "fourkites"},
        {"name": "Shippo", "lever": "shippo"},
        {"name": "AfterShip", "greenhouse": "aftership"},
        {"name": "Narvar", "greenhouse": "narvar"},
    ],
    "travel": [
        {"name": "TripAdvisor", "greenhouse": "tripadvisor"},
        {"name": "Kayak", "greenhouse": "kayak"},
        {"name": "Skyscanner", "greenhouse": "skyscanner"},
    ],
    "autonomous_vehicles": [
        {"name": "Waymo", "greenhouse": "waymo"},
        {"name": "Zoox", "lever": "zoox"},
        {"name": "Nuro", "greenhouse": "nuro"},
        {"name": "Niantic", "greenhouse": "niantic"},
    ],
    "climate_energy": [
        {"name": "Watershed", "greenhouse": "watershed"},
        {"name": "Sunnova", "greenhouse": "sunnova"},
        {"name": "Apeel", "greenhouse": "apeel"},
    ],
    "security": [
        {"name": "Bitwarden", "greenhouse": "bitwarden"},
        {"name": "Root Insurance", "greenhouse": "root"},
    ],
    "gaming_media": [
        {"name": "Epic Games", "greenhouse": "epicgames"},
        {"name": "Unity", "greenhouse": "unity3d"},
        {"name": "Vimeo", "greenhouse": "vimeo"},
        {"name": "Disney", "greenhouse": "disney"},
        {"name": "Fox", "greenhouse": "fox"},
    ],
    "consulting": [
        {"name": "TCS", "greenhouse": "tcs"},
    ],
}

# Strict People Analytics job title keywords
# Only match jobs directly related to HR/People Analytics
JOB_TITLE_KEYWORDS = [
    # Core People Analytics
    "people analytics",
    "hr analytics",
    "workforce analytics",
    "people data",
    "hr data analyst",
    "people insights",
    "talent analytics",
    "employee analytics",

    # HRIS & Systems
    "hris analyst",
    "hris manager",
    "workday analyst",
    "workday administrator",

    # Compensation & Benefits
    "compensation analyst",
    "compensation manager",
    "total rewards",
    "benefits analyst",
    "benefits manager",

    # People Operations
    "people operations analyst",
    "people ops analyst",
    "hr operations analyst",

    # Talent & Recruiting Analytics
    "recruiting analyst",
    "recruiting operations",
    "talent acquisition analyst",

    # HR Reporting
    "hr reporting",
    "people reporting",
    "workforce planning",

    # Senior/Leadership
    "head of people analytics",
    "director of people analytics",
    "vp people analytics",
    "chief people officer",
    "head of hr",
    "head of people",
]

# Keywords that indicate People Analytics content in descriptions
DESCRIPTION_KEYWORDS = [
    "people analytics", "workforce analytics", "hr analytics",
    "employee data", "headcount", "attrition", "retention analysis",
    "employee engagement", "pulse survey", "workforce planning",
    "hris", "workday", "successfactors",
]

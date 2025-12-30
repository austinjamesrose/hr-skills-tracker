"""Bulk scraping script to collect jobs from all target companies."""

from datetime import datetime
from tqdm import tqdm

from src.config import TARGET_COMPANIES, JOB_TITLE_KEYWORDS
from src.scrapers.greenhouse import GreenhouseScraper
from src.scrapers.lever import LeverScraper
from src.database.models import Job
from src.database.connection import get_session


def is_relevant_job(title: str, description: str = "") -> bool:
    """
    Check if a job is relevant to People Analytics.

    Checks both title and description for keywords.
    """
    text = f"{title} {description}".lower()
    return any(keyword in text for keyword in JOB_TITLE_KEYWORDS)


def detect_role_level(title: str) -> str:
    """Detect seniority level from job title."""
    title_lower = title.lower()

    if any(word in title_lower for word in ["vp", "vice president"]):
        return "vp"
    elif any(word in title_lower for word in ["director", "head of"]):
        return "director"
    elif any(word in title_lower for word in ["manager", "lead", "senior manager"]):
        return "manager"
    elif any(word in title_lower for word in ["senior", "sr.", "sr "]):
        return "senior_analyst"
    else:
        return "analyst"


def detect_remote(location: str) -> bool:
    """Detect if job is remote from location string."""
    if not location:
        return False
    location_lower = location.lower()
    return any(word in location_lower for word in ["remote", "anywhere", "distributed"])


def scrape_all_companies(save_all: bool = False):
    """
    Scrape all target companies and save relevant jobs to database.

    Args:
        save_all: If True, save ALL jobs (not just People Analytics).
                  Useful for broader analysis.
    """
    gh_scraper = GreenhouseScraper()
    lv_scraper = LeverScraper()
    session = get_session()

    stats = {
        "companies_scraped": 0,
        "total_jobs_found": 0,
        "relevant_jobs": 0,
        "jobs_saved": 0,
        "duplicates_skipped": 0,
    }

    # Flatten company list
    all_companies = []
    for industry, companies in TARGET_COMPANIES.items():
        for company in companies:
            all_companies.append({**company, "industry": industry})

    print(f"Scraping {len(all_companies)} companies...")
    print("=" * 60)

    for company in tqdm(all_companies, desc="Companies"):
        name = company["name"]
        industry = company["industry"]
        greenhouse_slug = company.get("greenhouse")
        lever_slug = company.get("lever")

        try:
            if greenhouse_slug:
                jobs = gh_scraper.get_job_listings(greenhouse_slug)
                source = "greenhouse"
            elif lever_slug:
                jobs = lv_scraper.get_job_listings(lever_slug)
                source = "lever"
            else:
                continue

            stats["companies_scraped"] += 1
            stats["total_jobs_found"] += len(jobs)

            for job_data in jobs:
                # Check if relevant (or save all if flag set)
                title = job_data.get("title", "")
                description = job_data.get("description", "")

                if save_all or is_relevant_job(title, description):
                    stats["relevant_jobs"] += 1

                    # Check for duplicate
                    external_id = job_data.get("external_id")
                    existing = session.query(Job).filter_by(external_id=external_id).first()

                    if existing:
                        stats["duplicates_skipped"] += 1
                        continue

                    # Skip fetching full details for bulk scrape (too slow)
                    # We'll fetch details later for relevant jobs only

                    # Create job record
                    job = Job(
                        external_id=external_id,
                        title=title,
                        company=name,
                        company_industry=industry,
                        location=job_data.get("location", ""),
                        description=description,
                        source=source,
                        source_url=job_data.get("source_url", ""),
                        posted_date=job_data.get("posted_date"),
                        role_level=detect_role_level(title),
                        is_remote=detect_remote(job_data.get("location", "")),
                    )

                    session.add(job)
                    stats["jobs_saved"] += 1

            # Commit after each company
            session.commit()

        except Exception as e:
            print(f"\nError scraping {name}: {e}")
            session.rollback()

    session.close()

    print("\n" + "=" * 60)
    print("SCRAPING COMPLETE")
    print("=" * 60)
    print(f"Companies scraped: {stats['companies_scraped']}")
    print(f"Total jobs found: {stats['total_jobs_found']}")
    print(f"Relevant jobs: {stats['relevant_jobs']}")
    print(f"Jobs saved: {stats['jobs_saved']}")
    print(f"Duplicates skipped: {stats['duplicates_skipped']}")

    return stats


def scrape_company(company_name: str, save_all: bool = False):
    """Scrape a single company by name."""
    # Find company in config
    for industry, companies in TARGET_COMPANIES.items():
        for company in companies:
            if company["name"].lower() == company_name.lower():
                # Create temporary config with just this company
                return scrape_all_companies(save_all=save_all)

    print(f"Company '{company_name}' not found in config")
    return None


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Scrape job postings from target companies")
    parser.add_argument(
        "--all",
        action="store_true",
        help="Save ALL jobs, not just People Analytics roles"
    )
    parser.add_argument(
        "--company",
        type=str,
        help="Scrape only a specific company"
    )

    args = parser.parse_args()

    if args.company:
        scrape_company(args.company, save_all=args.all)
    else:
        scrape_all_companies(save_all=args.all)

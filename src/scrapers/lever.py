"""Scraper for Lever job boards."""

from typing import Optional
from datetime import datetime
from src.scrapers.base import BaseScraper
from src.config import JOB_TITLE_KEYWORDS


class LeverScraper(BaseScraper):
    """
    Scraper for companies using Lever job boards.

    Lever job boards follow a consistent URL pattern:
    - Job listings: https://jobs.lever.co/{company}/
    - JSON API: https://api.lever.co/v0/postings/{company}?mode=json
    - Job details included in listings API (no separate call needed)
    """

    API_URL = "https://api.lever.co/v0/postings"

    def get_job_listings(self, company_slug: str) -> list[dict]:
        """
        Get all job listings for a company from Lever.

        Lever's API returns full job details in the listings endpoint,
        so we don't need a separate details call.

        Args:
            company_slug: The company's Lever board name (e.g., "netflix")

        Returns:
            List of job dictionaries with full info
        """
        url = f"{self.API_URL}/{company_slug}?mode=json"
        data = self.get_json(url)

        if not data:
            print(f"No jobs found for {company_slug}")
            return []

        jobs = []
        for job in data:
            # Lever includes full description in listings
            description = job.get("descriptionPlain", "")
            if not description:
                # Fall back to HTML description
                description = self._html_to_text(job.get("description", ""))

            # Build location string
            location = job.get("workplaceType", "")
            if job.get("categories", {}).get("location"):
                location = job["categories"]["location"]

            jobs.append({
                "external_id": f"lever_{job['id']}",
                "title": job.get("text", ""),
                "location": location,
                "description": description,
                "source": "lever",
                "source_url": job.get("hostedUrl", ""),
                "posted_date": self._parse_timestamp(job.get("createdAt")),
                "departments": [job.get("categories", {}).get("team", "")],
                "commitment": job.get("categories", {}).get("commitment", ""),  # Full-time, etc.
            })

        return jobs

    def get_job_details(self, job_url: str) -> Optional[dict]:
        """
        Get full details for a single Lever job posting.

        Note: Lever includes full details in the listings API,
        so this method is mainly for compatibility with the base class.

        Args:
            job_url: Full URL to the job posting

        Returns:
            Job details dictionary or None
        """
        # Extract job ID from URL (format: jobs.lever.co/company/job-id)
        parts = job_url.rstrip("/").split("/")
        if len(parts) < 2:
            print(f"Could not parse Lever URL: {job_url}")
            return None

        job_id = parts[-1]
        company_slug = parts[-2]

        # Fetch all jobs and find the matching one
        all_jobs = self.get_job_listings(company_slug)
        for job in all_jobs:
            if job["external_id"] == f"lever_{job_id}":
                return job

        return None

    def get_people_analytics_jobs(self, company_slug: str, company_name: str, industry: str) -> list[dict]:
        """
        Get only People Analytics related jobs for a company.

        Args:
            company_slug: The company's Lever board name
            company_name: Human-readable company name
            industry: Industry category (tech, healthcare, finance, hr_tech)

        Returns:
            List of relevant jobs with full details
        """
        print(f"Scraping {company_name} ({company_slug}) [Lever]...")

        # Get all job listings (Lever includes full details)
        all_jobs = self.get_job_listings(company_slug)
        print(f"  Found {len(all_jobs)} total jobs")

        # Filter to People Analytics related roles
        relevant_jobs = []
        for job in all_jobs:
            if self._is_relevant_job(job["title"]):
                job["company"] = company_name
                job["company_industry"] = industry
                job["role_level"] = self._detect_role_level(job["title"])
                job["is_remote"] = self._detect_remote(job["location"])
                relevant_jobs.append(job)

        print(f"  Found {len(relevant_jobs)} People Analytics jobs")
        return relevant_jobs

    def _is_relevant_job(self, title: str) -> bool:
        """Check if a job title matches our People Analytics keywords."""
        title_lower = title.lower()
        return any(keyword in title_lower for keyword in JOB_TITLE_KEYWORDS)

    def _detect_role_level(self, title: str) -> str:
        """Detect the seniority level from job title."""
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

    def _detect_remote(self, location: str) -> bool:
        """Detect if a job is remote from location string."""
        if not location:
            return False
        location_lower = location.lower()
        return any(word in location_lower for word in ["remote", "anywhere", "distributed"])

    def _parse_timestamp(self, timestamp: Optional[int]) -> Optional[datetime]:
        """Parse a Unix timestamp (milliseconds) from the API."""
        if not timestamp:
            return None
        try:
            # Lever uses milliseconds
            return datetime.fromtimestamp(timestamp / 1000)
        except (ValueError, TypeError):
            return None

    def _html_to_text(self, html: str) -> str:
        """Convert HTML to plain text."""
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, "lxml")
        return soup.get_text(separator="\n", strip=True)


# Quick test
if __name__ == "__main__":
    scraper = LeverScraper()

    # Test with Netflix (known Lever user)
    jobs = scraper.get_job_listings("netflix")
    print(f"\nNetflix: {len(jobs)} total jobs")

    if jobs:
        print("\nSample job titles:")
        for job in jobs[:5]:
            print(f"  - {job['title']}")

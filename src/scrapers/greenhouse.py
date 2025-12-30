"""Scraper for Greenhouse job boards."""

import re
from typing import Optional
from datetime import datetime
from src.scrapers.base import BaseScraper
from src.config import JOB_TITLE_KEYWORDS


class GreenhouseScraper(BaseScraper):
    """
    Scraper for companies using Greenhouse job boards.

    Greenhouse job boards follow a consistent URL pattern:
    - Job listings: https://boards.greenhouse.io/{company}/
    - Job details: https://boards.greenhouse.io/{company}/jobs/{job_id}
    - JSON API: https://boards-api.greenhouse.io/v1/boards/{company}/jobs
    """

    BASE_URL = "https://boards.greenhouse.io"
    API_URL = "https://boards-api.greenhouse.io/v1/boards"

    def get_job_listings(self, company_slug: str) -> list[dict]:
        """
        Get all job listings for a company from Greenhouse.

        Uses the JSON API for more reliable data extraction.

        Args:
            company_slug: The company's Greenhouse board name (e.g., "stripe")

        Returns:
            List of job dictionaries with basic info
        """
        url = f"{self.API_URL}/{company_slug}/jobs"
        data = self.get_json(url)

        if not data or "jobs" not in data:
            print(f"No jobs found for {company_slug}")
            return []

        jobs = []
        for job in data["jobs"]:
            jobs.append({
                "external_id": f"greenhouse_{job['id']}",
                "title": job.get("title", ""),
                "location": job.get("location", {}).get("name", ""),
                "source": "greenhouse",
                "source_url": job.get("absolute_url", ""),
                "posted_date": self._parse_date(job.get("updated_at")),
            })

        return jobs

    def get_job_details(self, job_url: str) -> Optional[dict]:
        """
        Get full details for a single Greenhouse job posting.

        Args:
            job_url: Full URL to the job posting

        Returns:
            Job details including full description, or None if failed
        """
        # Extract job ID from URL
        match = re.search(r"/jobs/(\d+)", job_url)
        if not match:
            print(f"Could not extract job ID from {job_url}")
            return None

        job_id = match.group(1)

        # Extract company slug from URL
        slug_match = re.search(r"greenhouse\.io/([^/]+)/", job_url)
        if not slug_match:
            print(f"Could not extract company from {job_url}")
            return None

        company_slug = slug_match.group(1)

        # Use the API for job details
        api_url = f"{self.API_URL}/{company_slug}/jobs/{job_id}"
        data = self.get_json(api_url)

        if not data:
            return None

        # Parse the description (it's HTML)
        description_html = data.get("content", "")
        description_text = self._html_to_text(description_html)

        return {
            "external_id": f"greenhouse_{data['id']}",
            "title": data.get("title", ""),
            "location": data.get("location", {}).get("name", ""),
            "description": description_text,
            "description_html": description_html,
            "source": "greenhouse",
            "source_url": data.get("absolute_url", ""),
            "posted_date": self._parse_date(data.get("updated_at")),
            "departments": [d.get("name") for d in data.get("departments", [])],
        }

    def get_people_analytics_jobs(self, company_slug: str, company_name: str, industry: str) -> list[dict]:
        """
        Get only People Analytics related jobs for a company.

        Filters job listings to only include roles matching our target keywords.

        Args:
            company_slug: The company's Greenhouse board name
            company_name: Human-readable company name
            industry: Industry category (tech, healthcare, finance, hr_tech)

        Returns:
            List of relevant jobs with full details
        """
        print(f"Scraping {company_name} ({company_slug})...")

        # Get all job listings
        all_jobs = self.get_job_listings(company_slug)
        print(f"  Found {len(all_jobs)} total jobs")

        # Filter to People Analytics related roles
        relevant_jobs = []
        for job in all_jobs:
            if self._is_relevant_job(job["title"]):
                # Get full details for relevant jobs
                details = self.get_job_details(job["source_url"])
                if details:
                    details["company"] = company_name
                    details["company_industry"] = industry
                    details["role_level"] = self._detect_role_level(job["title"])
                    details["is_remote"] = self._detect_remote(job["location"])
                    relevant_jobs.append(details)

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
        location_lower = location.lower()
        return any(word in location_lower for word in ["remote", "anywhere", "distributed"])

    def _parse_date(self, date_str: Optional[str]) -> Optional[datetime]:
        """Parse a date string from the API."""
        if not date_str:
            return None
        try:
            # Greenhouse uses ISO format: 2024-01-15T10:30:00-05:00
            return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        except ValueError:
            return None

    def _html_to_text(self, html: str) -> str:
        """Convert HTML to plain text."""
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(html, "lxml")
        return soup.get_text(separator="\n", strip=True)


# Quick test
if __name__ == "__main__":
    scraper = GreenhouseScraper()

    # Test with Lattice (HR Tech company, likely to have PA roles)
    jobs = scraper.get_people_analytics_jobs("lattice", "Lattice", "hr_tech")

    for job in jobs:
        print(f"\n{'='*60}")
        print(f"Title: {job['title']}")
        print(f"Company: {job['company']}")
        print(f"Location: {job['location']}")
        print(f"Level: {job['role_level']}")
        print(f"Remote: {job['is_remote']}")
        print(f"URL: {job['source_url']}")
        print(f"Description preview: {job['description'][:200]}...")

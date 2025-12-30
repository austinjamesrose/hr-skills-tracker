"""Base scraper class with common functionality."""

import time
from abc import ABC, abstractmethod
from typing import Optional
import requests
from bs4 import BeautifulSoup
from src.config import REQUEST_DELAY_SECONDS, USER_AGENT


class BaseScraper(ABC):
    """
    Base class for all job board scrapers.

    Provides common functionality like:
    - Making HTTP requests with proper headers
    - Rate limiting to be respectful to servers
    - Parsing HTML with BeautifulSoup
    """

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
        })
        self.delay = REQUEST_DELAY_SECONDS

    def get_page(self, url: str) -> Optional[BeautifulSoup]:
        """
        Fetch a page and return parsed HTML.

        Args:
            url: The URL to fetch

        Returns:
            BeautifulSoup object or None if request failed
        """
        try:
            # Be respectful - wait between requests
            time.sleep(self.delay)

            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            return BeautifulSoup(response.text, "lxml")

        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None

    def get_json(self, url: str) -> Optional[dict]:
        """
        Fetch JSON data from a URL.

        Args:
            url: The URL to fetch

        Returns:
            Parsed JSON as dict or None if request failed
        """
        try:
            time.sleep(self.delay)

            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            return response.json()

        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}")
            return None

    @abstractmethod
    def get_job_listings(self, company_slug: str) -> list[dict]:
        """
        Get all job listings for a company.

        Args:
            company_slug: The company identifier on the job board

        Returns:
            List of job dictionaries
        """
        pass

    @abstractmethod
    def get_job_details(self, job_url: str) -> Optional[dict]:
        """
        Get full details for a single job posting.

        Args:
            job_url: URL to the job posting

        Returns:
            Job details dictionary or None
        """
        pass

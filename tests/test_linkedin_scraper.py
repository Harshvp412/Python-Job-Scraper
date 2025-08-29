#!/usr/bin/env python3
"""Test file for LinkedIn Scraper enhanced functionality."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

import pytest
from scrapers.linkedin_scraper import LinkedInScraper


class TestLinkedInScraper:
    """Test class for LinkedIn Scraper."""
    
    @pytest.fixture
    async def scraper(self):
        """Create a scraper instance for testing."""
        scraper = LinkedInScraper()
        await scraper.setup_browser(headless=True)
        yield scraper
        await scraper.cleanup()
    
    @pytest.mark.asyncio
    async def test_scraper_initialization(self, scraper):
        """Test scraper initialization."""
        assert scraper.platform_name == "LinkedIn"
        assert scraper.browser is not None
        assert scraper.page is not None
        assert len(scraper.search_terms) > 0
    
    @pytest.mark.asyncio
    async def test_keyword_scraping(self, scraper):
        """Test keyword-based scraping."""
        # Test with a small target first
        jobs = await scraper._scrape_keyword("python developer", 10)
        assert isinstance(jobs, list)
        assert len(jobs) > 0
        assert len(jobs) <= 10
        
        # Check job structure
        if jobs:
            job = jobs[0]
            assert "title" in job
            assert "company" in job
            assert "location" in job
            assert "source" in job
            assert job["source"] == "linkedin"
    
    @pytest.mark.asyncio
    async def test_job_extraction(self, scraper):
        """Test job extraction from page."""
        # Navigate to a job page first
        await scraper.page.goto("https://www.linkedin.com/jobs/search/?keywords=python%20developer", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        jobs = await scraper._extract_jobs_from_page()
        assert isinstance(jobs, list)
        # Should find some jobs on the page
    
    @pytest.mark.asyncio
    async def test_large_scale_scraping(self, scraper):
        """Test large-scale scraping (100+ jobs)."""
        # This is a more intensive test
        jobs = await scraper.scrape_jobs(target_count=100)
        assert isinstance(jobs, list)
        assert len(jobs) > 0
        # Should get at least some jobs, ideally close to 100


async def run_basic_tests():
    """Run basic tests without pytest."""
    print("🧪 Running Basic LinkedIn Scraper Tests")
    print("=" * 50)
    
    try:
        scraper = LinkedInScraper()
        await scraper.setup_browser(headless=True)
        
        print("✅ Scraper initialized successfully")
        
        # Test basic functionality
        print("🔍 Testing basic scraping...")
        jobs = await scraper.scrape_jobs(target_count=50)
        
        print(f"📊 Results: {len(jobs)} jobs scraped")
        if jobs:
            print(f"   Sample job: {jobs[0]['title'][:50]}... at {jobs[0]['company'][:30]}...")
        
        await scraper.cleanup()
        print("✅ Tests completed successfully")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(run_basic_tests())

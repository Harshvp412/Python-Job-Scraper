#!/usr/bin/env python3
"""Test file for Naukri Scraper enhanced functionality."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

import pytest
from scrapers.naukri_scraper import NaukriScraper


class TestNaukriScraper:
    """Test class for Naukri Scraper."""
    
    @pytest.fixture
    async def scraper(self):
        """Create a scraper instance for testing."""
        scraper = NaukriScraper()
        await scraper.setup_browser(headless=True)
        yield scraper
        await scraper.cleanup()
    
    @pytest.mark.asyncio
    async def test_scraper_initialization(self, scraper):
        """Test scraper initialization."""
        assert scraper.platform_name == "Naukri"
        assert scraper.browser is not None
        assert scraper.page is not None
        assert len(scraper.departments) > 0
        assert len(scraper.locations) > 0
        assert len(scraper.experience_levels) > 0
        assert len(scraper.company_types) > 0
    
    @pytest.mark.asyncio
    async def test_department_scraping(self, scraper):
        """Test department-based scraping."""
        # Test with a small target first
        jobs = await scraper._scrape_department("IT", 10)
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
            assert job["source"] == "naukri"
    
    @pytest.mark.asyncio
    async def test_location_scraping(self, scraper):
        """Test location-based scraping."""
        jobs = await scraper._scrape_location("Mumbai", 5)
        assert isinstance(jobs, list)
        assert len(jobs) <= 5
    
    @pytest.mark.asyncio
    async def test_experience_scraping(self, scraper):
        """Test experience-based scraping."""
        jobs = await scraper._scrape_experience("Fresher", 5)
        assert isinstance(jobs, list)
        assert len(jobs) <= 5
    
    @pytest.mark.asyncio
    async def test_company_type_scraping(self, scraper):
        """Test company type scraping."""
        jobs = await scraper._scrape_company_type("Startup", 5)
        assert isinstance(jobs, list)
        assert len(jobs) <= 5
    
    @pytest.mark.asyncio
    async def test_job_extraction(self, scraper):
        """Test job extraction from page."""
        # Navigate to a job page first
        await scraper.page.goto("https://www.naukri.com/it-jobs", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        jobs = await scraper._extract_jobs_from_page()
        assert isinstance(jobs, list)
        # Should find some jobs on the page
    
    @pytest.mark.asyncio
    async def test_fallback_extraction(self, scraper):
        """Test fallback job extraction."""
        # Navigate to a job page first
        await scraper.page.goto("https://www.naukri.com/it-jobs", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        jobs = await scraper._extract_jobs_fallback()
        assert isinstance(jobs, list)
    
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
    print("🧪 Running Basic Naukri Scraper Tests")
    print("=" * 50)
    
    try:
        scraper = NaukriScraper()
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

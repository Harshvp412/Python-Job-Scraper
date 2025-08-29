#!/usr/bin/env python3
"""Base scraper class with common functionality."""

import asyncio
import random
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any, Optional
from playwright.async_api import async_playwright, Browser, Page
from loguru import logger


class BaseScraper(ABC):
    """Base class for all job scrapers."""
    
    def __init__(self, platform_name: str):
        self.platform_name = platform_name
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        
    async def setup_browser(self, headless: bool = True):
        """Setup browser for scraping."""
        try:
            playwright = await async_playwright().start()
            
            # Launch browser with optimized settings
            self.browser = await playwright.chromium.launch(
                headless=headless,
                args=[
                    '--no-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-blink-features=AutomationControlled',
                    '--disable-extensions',
                    '--disable-plugins',
                    '--disable-images',  # Don't load images for speed
                    '--disable-web-security'
                ]
            )
            
            # Create context with JavaScript enabled
            context = await self.browser.new_context(
                user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                viewport={'width': 1920, 'height': 1080},
                java_script_enabled=True
            )
            
            self.page = await context.new_page()
            logger.info(f"Browser setup completed for {self.platform_name} scraping")
            
        except Exception as e:
            logger.error(f"Error setting up browser for {self.platform_name}: {e}")
            raise
    
    async def cleanup(self):
        """Clean up browser resources."""
        if self.browser:
            await self.browser.close()
            logger.info(f"Browser closed for {self.platform_name}")
    
    async def safe_sleep(self, min_seconds: float = 1.0, max_seconds: float = 3.0):
        """Safe sleep with random duration to avoid detection."""
        duration = random.uniform(min_seconds, max_seconds)
        await asyncio.sleep(duration)
    
    def _clean_text(self, text: str, max_length: int = 200) -> str:
        """Clean and truncate text to fit database constraints."""
        if not text:
            return ""
        cleaned = text.strip()
        return cleaned[:max_length] if len(cleaned) > max_length else cleaned
    
    def _clean_job_data(self, job_data: Dict[str, Any]) -> Dict[str, Any]:
        """Clean job data to fit database constraints."""
        cleaned = {}
        
        # Clean required fields
        cleaned['title'] = self._clean_text(job_data.get('title', ''), 200)
        cleaned['company'] = self._clean_text(job_data.get('company', ''), 100)
        cleaned['location'] = self._clean_text(job_data.get('location', ''), 100)
        
        # Clean optional fields
        cleaned['experience'] = self._clean_text(job_data.get('experience', ''), 100)
        cleaned['salary'] = self._clean_text(job_data.get('salary', ''), 100)
        cleaned['posted_date'] = self._clean_text(job_data.get('posted_date', ''), 100)
        
        # Clean skills
        skills = job_data.get('skills', [])
        if isinstance(skills, str):
            skills = [skills]
        cleaned['skills'] = skills[:10] if skills else []
        
        # Add metadata
        cleaned['job_url'] = job_data.get('job_url', '') or 'Not specified'
        cleaned['source'] = self.platform_name.lower()
        cleaned['scraped_at'] = job_data.get('scraped_at', datetime.utcnow().isoformat())
        
        return cleaned
    
    def _remove_duplicates(self, jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate jobs based on URL."""
        seen_urls = set()
        unique_jobs = []
        
        for job in jobs:
            if job.get('job_url') and job['job_url'] not in seen_urls:
                seen_urls.add(job['job_url'])
                unique_jobs.append(job)
        
        return unique_jobs
    
    @abstractmethod
    async def scrape_jobs(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape jobs to meet the target count."""
        pass
    
    async def __aenter__(self):
        """Async context manager entry."""
        await self.setup_browser()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.cleanup()

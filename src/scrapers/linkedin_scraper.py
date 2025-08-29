#!/usr/bin/env python3
"""Enhanced LinkedIn scraper focused on RESULTS - minimum target jobs."""

import asyncio
import random
import time
from datetime import datetime
from typing import List, Optional, Dict, Any
from loguru import logger

from .base_scraper import BaseScraper


class LinkedInScraper(BaseScraper):
    """Enhanced LinkedIn scraper focused on RESULTS - minimum target jobs."""
    
    def __init__(self):
        super().__init__("LinkedIn")
        
        # Focus on high-yield search terms that actually work
        self.search_keywords = [
            # High-yield technology roles
            "python developer", "java developer", "javascript developer", "react developer",
            "full stack developer", "frontend developer", "backend developer", "devops engineer",
            "data engineer", "machine learning engineer", "ai engineer", "cloud engineer",
            "cybersecurity engineer", "software engineer", "data scientist", "data analyst",
            "node.js developer", "angular developer", "vue developer", "mobile developer",
            
            # High-yield business roles
            "business analyst", "product manager", "project manager", "scrum master",
            "sales manager", "marketing manager", "hr manager", "finance analyst",
            "operations manager", "consultant", "strategy analyst"
        ]
        
        # Major cities with high job density
        self.locations = [
            "India", "Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune",
            "Gurgaon", "Noida", "Kolkata", "Ahmedabad", "Remote"
        ]
        
        # High-yield experience levels
        self.experience_levels = [
            "Entry level", "Associate", "Mid-Senior level", "Senior", "Executive"
        ]
        
        # High-yield industries
        self.industries = [
            "Technology", "Information Technology", "Software Development",
            "Financial Services", "Healthcare", "Manufacturing", "Retail"
        ]
    
    async def scrape_jobs(self, target_count: int = 1000) -> List[Dict[str, Any]]:
        """Scrape minimum target jobs using multiple strategies."""
        try:
            await self.setup_browser(headless=False)
            all_jobs = []
            
            print(f"🎯 Target: MINIMUM {target_count} jobs from LinkedIn")
            print(f"📊 Strategy: Multiple approaches to guarantee results")
            print("=" * 60)
            
            # Strategy 1: Keyword-based scraping
            print("\n📊 Phase 1: Keyword-based Scraping")
            keyword_jobs = await self._scrape_by_keywords()
            all_jobs.extend(keyword_jobs)
            print(f"✅ Keyword jobs: {len(keyword_jobs)}")
            
            # Strategy 2: Location-based scraping if needed
            if len(all_jobs) < target_count:
                remaining = target_count - len(all_jobs)
                print(f"\n📊 Phase 2: Location-based Scraping (Target: {remaining} jobs)")
                location_jobs = await self._scrape_by_locations(remaining)
                all_jobs.extend(location_jobs)
                print(f"✅ Location jobs: {len(location_jobs)}")
            
            # Strategy 3: Experience-based scraping if needed
            if len(all_jobs) < target_count:
                remaining = target_count - len(all_jobs)
                print(f"\n📊 Phase 3: Experience-based Scraping (Target: {remaining} jobs)")
                experience_jobs = await self._scrape_by_experience(remaining)
                all_jobs.extend(experience_jobs)
                print(f"✅ Experience jobs: {len(experience_jobs)}")
            
            # Strategy 4: Industry-based scraping if needed
            if len(all_jobs) < target_count:
                remaining = target_count - len(all_jobs)
                print(f"\n📊 Phase 4: Industry-based Scraping (Target: {remaining} jobs)")
                industry_jobs = await self._scrape_by_industries(remaining)
                all_jobs.extend(industry_jobs)
                print(f"✅ Industry jobs: {len(industry_jobs)}")
            
            # Strategy 5: Generic searches if still not at target
            if len(all_jobs) < target_count:
                remaining = target_count - len(all_jobs)
                print(f"\n📊 Phase 5: Generic Search Scraping (Target: {remaining} jobs)")
                generic_jobs = await self._scrape_generic_searches(remaining)
                all_jobs.extend(generic_jobs)
                print(f"✅ Generic jobs: {len(generic_jobs)}")
            
            # Remove duplicates
            unique_jobs = self._remove_duplicates(all_jobs)
            
            print(f"\n🎉 Total unique jobs scraped: {len(unique_jobs)}")
            if len(unique_jobs) >= target_count:
                print(f"✅ SUCCESS: Target of minimum {target_count} jobs achieved!")
            else:
                print(f"⚠️  Target not met: {len(unique_jobs)}/{target_count} jobs")
            
            return unique_jobs
            
        except Exception as e:
            logger.error(f"Error in LinkedIn scraping: {e}")
            return []
        finally:
            await self.cleanup()
    
    async def _scrape_by_keywords(self) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield keywords."""
        jobs = []
        
        for keyword in self.search_keywords:
            if len(jobs) >= 800:  # Target 800 jobs from keywords
                break
                
            print(f"   🔍 Scraping: {keyword}")
            try:
                keyword_jobs = await self._scrape_keyword(keyword, max_jobs=60)
                jobs.extend(keyword_jobs)
                print(f"      ✅ Found {len(keyword_jobs)} jobs")
                
                await self.safe_sleep(2, 3)  # Reasonable delay
                
            except Exception as e:
                print(f"      ❌ Failed: {e}")
                continue
        
        return jobs
    
    async def _scrape_by_locations(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield locations."""
        jobs = []
        
        for location in self.locations:
            if len(jobs) >= target_count:
                break
                
            print(f"   🌍 Scraping: {location}")
            try:
                location_jobs = await self._scrape_location(location, max_jobs=80)
                jobs.extend(location_jobs)
                print(f"      ✅ Found {len(location_jobs)} jobs")
                
                await self.safe_sleep(2, 3)
                
            except Exception as e:
                print(f"      ❌ Failed: {e}")
                continue
        
        return jobs
    
    async def _scrape_by_experience(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield experience levels."""
        jobs = []
        
        for experience in self.experience_levels:
            if len(jobs) >= target_count:
                break
                
            print(f"   👔 Scraping: {experience}")
            try:
                experience_jobs = await self._scrape_experience_level(experience, max_jobs=80)
                jobs.extend(experience_jobs)
                print(f"      ✅ Found {len(experience_jobs)} jobs")
                
                await self.safe_sleep(2, 3)
                
            except Exception as e:
                print(f"      ❌ Failed: {e}")
                continue
        
        return jobs
    
    async def _scrape_by_industries(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield industries."""
        jobs = []
        
        for industry in self.industries:
            if len(jobs) >= target_count:
                break
                
            print(f"   🏭 Scraping: {industry}")
            try:
                industry_jobs = await self._scrape_industry(industry, max_jobs=80)
                jobs.extend(industry_jobs)
                print(f"      ✅ Found {len(industry_jobs)} jobs")
                
                await self.safe_sleep(2, 3)
                
            except Exception as e:
                print(f"      ❌ Failed: {e}")
                continue
        
        return jobs
    
    async def _scrape_generic_searches(self, target_count: int) -> List[Dict[str, Any]]:
        """Generic searches to fill remaining jobs."""
        jobs = []
        generic_terms = ["developer", "engineer", "analyst", "manager", "specialist"]
        
        for term in generic_terms:
            if len(jobs) >= target_count:
                break
                
            print(f"   🔍 Generic scraping: {term}")
            try:
                generic_jobs = await self._scrape_keyword(term, max_jobs=100)
                jobs.extend(generic_jobs)
                print(f"      ✅ Found {len(generic_jobs)} jobs")
                
                await self.safe_sleep(2, 3)
                
            except Exception as e:
                print(f"      ❌ Failed: {e}")
                continue
        
        return jobs
    
    async def _scrape_keyword(self, keyword: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific keyword."""
        try:
            # Use LinkedIn's search URL structure
            search_url = f"https://www.linkedin.com/jobs/search/?keywords={keyword.replace(' ', '%20')}&location=India"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)  # Wait for page to load
            
            # Extract jobs from current page
            jobs = await self._extract_jobs_from_page()
            
            # Try to get more jobs by scrolling multiple times
            for scroll_round in range(5):  # Scroll 5 times
                if len(jobs) < max_jobs:
                    await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await self.safe_sleep(2, 3)
                    more_jobs = await self._extract_jobs_from_page()
                    jobs.extend(more_jobs)
                    print(f"         📄 Scroll {scroll_round + 1}: +{len(more_jobs)} jobs")
            
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping keyword {keyword}: {e}")
            return []
    
    async def _scrape_location(self, location: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific location."""
        try:
            # Use location-based search
            search_url = f"https://www.linkedin.com/jobs/search/?keywords=software%20developer&location={location.replace(' ', '%20')}"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            # Extract jobs from current page
            jobs = await self._extract_jobs_from_page()
            
            # Try to get more jobs by scrolling multiple times
            for scroll_round in range(5):
                if len(jobs) < max_jobs:
                    await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await self.safe_sleep(2, 3)
                    more_jobs = await self._extract_jobs_from_page()
                    jobs.extend(more_jobs)
            
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping location {location}: {e}")
            return []
    
    async def _scrape_experience_level(self, experience: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific experience level."""
        try:
            # Use experience-based search
            search_url = f"https://www.linkedin.com/jobs/search/?keywords=software%20developer&location=India&f_E={self._get_experience_filter(experience)}"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            # Extract jobs from current page
            jobs = await self._extract_jobs_from_page()
            
            # Try to get more jobs by scrolling multiple times
            for scroll_round in range(5):
                if len(jobs) < max_jobs:
                    await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await self.safe_sleep(2, 3)
                    more_jobs = await self._extract_jobs_from_page()
                    jobs.extend(more_jobs)
            
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping experience {experience}: {e}")
            return []
    
    async def _scrape_industry(self, industry: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific industry."""
        try:
            # Use industry-based search
            search_url = f"https://www.linkedin.com/jobs/search/?keywords=software%20developer&location=India&f_I={self._get_experience_filter(industry)}"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            # Extract jobs from current page
            jobs = await self._extract_jobs_from_page()
            
            # Try to get more jobs by scrolling multiple times
            for scroll_round in range(5):
                if len(jobs) < max_jobs:
                    await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await self.safe_sleep(2, 3)
                    more_jobs = await self._extract_jobs_from_page()
                    jobs.extend(more_jobs)
            
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping industry {industry}: {e}")
            return []
    
    def _get_experience_filter(self, experience: str) -> str:
        """Get LinkedIn experience level filter value."""
        experience_map = {
            "Entry level": "1",
            "Associate": "2", 
            "Mid-Senior level": "3",
            "Senior": "4",
            "Executive": "5"
        }
        return experience_map.get(experience, "1")
    
    async def _extract_jobs_from_page(self) -> List[Dict[str, Any]]:
        """Extract jobs from the current page."""
        try:
            await self.safe_sleep(1, 2)
            
            # Try multiple selectors for job elements
            selectors_to_try = [
                ".job-search-card", ".job-card-container", ".job-card-list__entity",
                ".jobs-search__results-list li", ".jobs-search__results-list li"
            ]
            
            job_elements = []
            for selector in selectors_to_try:
                try:
                    elements = await self.page.query_selector_all(selector)
                    if elements:
                        job_elements = elements
                        break
                except Exception:
                    continue
            
            if not job_elements:
                return []
            
            # Extract job information
            jobs = []
            for element in job_elements[:50]:  # Process up to 50 elements
                try:
                    job_info = await self._extract_job_info(element)
                    if job_info:
                        jobs.append(job_info)
                except Exception as e:
                    continue
            
            return jobs
            
        except Exception as e:
            logger.error(f"Error extracting jobs from page: {e}")
            return []
    
    async def _extract_job_info(self, element) -> Optional[Dict[str, Any]]:
        """Extract job information from LinkedIn job element."""
        try:
            # Extract job title
            title = await self._extract_text_with_selectors(element, [
                ".job-search-card__title", ".job-card-list__title", "h3", "h4",
                ".job-title", "[class*='title']"
            ])
            
            # Extract company name
            company = await self._extract_text_with_selectors(element, [
                ".job-search-card__subtitle", ".job-card-list__subtitle", ".job-company",
                "[class*='company']", "[class*='subtitle']"
            ])
            
            # Extract location
            location = await self._extract_text_with_selectors(element, [
                ".job-search-card__location", ".job-card-list__location", ".job-location",
                "[class*='location']"
            ])
            
            # Extract job URL
            job_url = await self._extract_job_url(element)
            
            if title and company:
                return {
                    "title": title,
                    "company": company,
                    "location": location if location else "Not specified",
                    "experience": "Not specified",
                    "salary": "Not specified",
                    "skills": [],
                    "posted_date": "Not specified",
                    "job_url": job_url,
                    "source": "linkedin",
                    "scraped_at": datetime.utcnow().isoformat()
                }
            
            return None
            
        except Exception as e:
            return None
    
    async def _extract_text_with_selectors(self, element, selectors: List[str]) -> str:
        """Extract text using multiple selectors."""
        for selector in selectors:
            try:
                text_element = await element.query_selector(selector)
                if text_element:
                    text = await text_element.text_content()
                    if text and text.strip():
                        return text.strip()
            except Exception:
                continue
        return ""
    
    async def _extract_job_url(self, element) -> str:
        """Extract job URL from element."""
        try:
            links = await element.query_selector_all("a")
            for link in links:
                href = await link.get_attribute("href")
                if href and "jobs/view" in href:
                    if not href.startswith("http"):
                        href = f"https://www.linkedin.com{href}"
                    return href
        except Exception:
            pass
        return ""


async def main():
    """Test the enhanced LinkedIn scraper."""
    scraper = LinkedInScraper()
    
    print("🚀 Enhanced LinkedIn Scraper - MINIMUM 1000 Jobs Target")
    print("This will use multiple strategies to guarantee minimum 1000 jobs")
    print()
    
    # Run the comprehensive scraping
    jobs = await scraper.scrape_jobs(1000)
    
    print(f"\n📊 Final Results:")
    print(f"Total jobs scraped: {len(jobs)}")
    if len(jobs) >= 1000:
        print(f"✅ SUCCESS: Target of minimum 1000 jobs achieved!")
    else:
        print(f"⚠️  Target not met: {len(jobs)}/1000 jobs")
    
    # Show sample jobs
    for i, job in enumerate(jobs[:5], 1):
        print(f"{i}. {job['title']} at {job['company']}")
        print(f"   Location: {job['location']}")
        print(f"   URL: {job['job_url']}")
        print()

if __name__ == "__main__":
    asyncio.run(main())

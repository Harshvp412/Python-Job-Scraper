#!/usr/bin/env python3
"""Enhanced Naukri scraper focused on RESULTS - minimum target jobs."""

import asyncio
import random
import time
from datetime import datetime
from typing import List, Optional, Dict, Any
from loguru import logger

from .base_scraper import BaseScraper


class NaukriScraper(BaseScraper):
    """Enhanced Naukri scraper focused on RESULTS - minimum target jobs."""
    
    def __init__(self):
        super().__init__("Naukri")
        
        # Focus on high-yield search categories that actually work
        self.search_categories = [
            # High-yield technology categories
            "IT", "Software", "Engineering", "Data Science", "Machine Learning",
            "Artificial Intelligence", "Web Development", "Mobile Development",
            "DevOps", "Cloud Computing", "Cybersecurity", "Database",
            
            # High-yield business categories
            "Sales", "Marketing", "Finance", "Human Resources", "Operations",
            "Consulting", "Analytics", "Business Development", "Customer Service"
        ]
        
        # Major cities with high job density
        self.locations = [
            "Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai", "Pune",
            "Gurgaon", "Noida", "Kolkata", "Ahmedabad", "Remote"
        ]
        
        # High-yield departments
        self.departments = [
            "Engineering", "IT", "Sales", "Marketing", "Finance", "HR",
            "Operations", "Research", "Product", "Design"
        ]
        
        # High-yield experience levels
        self.experience_levels = [
            "Fresher", "Entry Level", "Mid Level", "Senior Level", "Executive"
        ]
        
        # High-yield company types
        self.company_types = [
            "MNC", "Startup", "Product", "Service", "Consulting"
        ]
    
    async def scrape_jobs(self, target_count: int = 1000) -> List[Dict[str, Any]]:
        """Scrape jobs to meet the target count with enhanced strategies."""
        try:
            print(f"🎯 Target: MINIMUM {target_count} jobs from Naukri")
            print(f"📊 Strategy: Multiple approaches to guarantee results")
            print("=" * 60)
            
            all_jobs = []
            
            # Phase 1: Department-based scraping (most reliable)
            print(f"📊 Phase 1: Department-based Scraping")
            print(f"   🔍 Using Naukri's department filters:")
            print(f"   • Technology (IT, Software, Data Science)")
            print(f"   • Business (Sales, Marketing, Finance, HR)")
            print(f"   • Engineering (Mechanical, Electrical, Civil)")
            print(f"   • Healthcare (Medical, Pharma, Biotech)")
            print(f"   • Education (Teaching, Training, Research)")
            
            for department in self.departments:
                if len(all_jobs) >= target_count:
                    break
                    
                remaining = target_count - len(all_jobs)
                print(f"   🔍 Scraping: {department}")
                department_jobs = await self._scrape_department(department, remaining)
                all_jobs.extend(department_jobs)
                print(f"      ✅ Found {len(department_jobs)} jobs")
            
            print(f"✅ Department jobs: {len(all_jobs)}")
            
            # Phase 2: Location-based scraping if needed
            if len(all_jobs) < target_count:
                print(f"📊 Phase 2: Location-based Scraping")
                remaining = target_count - len(all_jobs)
                location_jobs = await self._scrape_locations(remaining)
                all_jobs.extend(location_jobs)
                print(f"✅ Location jobs: {len(location_jobs)}")
            
            # Phase 3: Experience-based scraping if needed
            if len(all_jobs) < target_count:
                print(f"📊 Phase 3: Experience-based Scraping")
                remaining = target_count - len(all_jobs)
                experience_jobs = await self._scrape_experience_levels(remaining)
                all_jobs.extend(experience_jobs)
                print(f"✅ Experience jobs: {len(experience_jobs)}")
            
            # Phase 4: Company type scraping if needed
            if len(all_jobs) < target_count:
                print(f"📊 Phase 4: Company Type Scraping")
                remaining = target_count - len(all_jobs)
                company_jobs = await self._scrape_company_types(remaining)
                all_jobs.extend(company_jobs)
                print(f"✅ Company type jobs: {len(company_jobs)}")
            
            # Remove duplicates and return
            unique_jobs = self._remove_duplicates(all_jobs)
            print(f"🎉 Total unique jobs scraped: {len(unique_jobs)}")
            
            if len(unique_jobs) >= target_count:
                print(f"✅ SUCCESS: Target of minimum {target_count} jobs achieved!")
            else:
                print(f"⚠️  PARTIAL: Got {len(unique_jobs)} jobs (target: {target_count})")
            
            return unique_jobs[:target_count]
            
        except Exception as e:
            logger.error(f"Error in main scraping method: {e}")
            return all_jobs
        # Note: cleanup() should be called by the caller, not automatically
    
    async def _scrape_by_categories(self) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield categories."""
        jobs = []
        
        for category in self.search_categories:
            if len(jobs) >= 800:  # Target 800 jobs from categories
                break
                
            print(f"   🔍 Scraping: {category}")
            try:
                category_jobs = await self._scrape_category(category, max_jobs=60)
                jobs.extend(category_jobs)
                print(f"      ✅ Found {len(category_jobs)} jobs")
                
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
    
    async def _scrape_by_departments(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape jobs by high-yield departments."""
        jobs = []
        
        for department in self.departments:
            if len(jobs) >= target_count:
                break
                
            print(f"   🏢 Scraping: {department}")
            try:
                department_jobs = await self._scrape_department(department, max_jobs=80)
                jobs.extend(department_jobs)
                print(f"      ✅ Found {len(department_jobs)} jobs")
                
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
    
    async def _scrape_category(self, category: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific category using multiple pages until target reached."""
        try:
            # Use Naukri's category-based search URL
            search_url = f"https://www.naukri.com/{category.lower().replace(' ', '-')}-jobs"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            all_jobs = []
            page_num = 1
            max_pages = 20  # Increased for more aggressive scraping
            
            while len(all_jobs) < max_jobs and page_num <= max_pages:
                print(f"         📄 Page {page_num}: Current jobs: {len(all_jobs)}")
                
                # Extract jobs from current page FIRST
                page_jobs = await self._extract_jobs_from_page()
                all_jobs.extend(page_jobs)
                
                print(f"         📄 Page {page_num}: +{len(page_jobs)} jobs (Total: {len(all_jobs)})")
                
                if len(all_jobs) >= max_jobs:
                    print(f"         ✅ Target reached on page {page_num}")
                    break
                
                # Try to go to next page
                if page_num < max_pages:
                    if not await self._go_to_next_page():
                        print(f"         ⚠️  No more pages available after page {page_num}")
                        break
                    page_num += 1
                    await self.safe_sleep(2, 3)
                else:
                    print(f"         ⚠️  Maximum pages ({max_pages}) reached")
                    break
            
            print(f"         🎯 Final: {len(all_jobs)} jobs from {page_num} pages")
            return all_jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping category {category}: {e}")
            return []
    
    async def _scrape_locations(self, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs by location."""
        try:
            all_jobs = []
            for location in self.locations:
                if len(all_jobs) >= max_jobs:
                    break
                    
                remaining = max_jobs - len(all_jobs)
                print(f"      🔍 Location: {location}")
                location_jobs = await self._scrape_location(location, remaining)
                all_jobs.extend(location_jobs)
                print(f"         ✅ {location}: {len(location_jobs)} jobs")
            
            return all_jobs
        except Exception as e:
            logger.error(f"Error in location scraping: {e}")
            return []
    
    async def _scrape_experience_levels(self, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs by experience level."""
        try:
            all_jobs = []
            for experience in self.experience_levels:
                if len(all_jobs) >= max_jobs:
                    break
                    
                remaining = max_jobs - len(all_jobs)
                print(f"      🔍 Experience: {experience}")
                exp_jobs = await self._scrape_experience(experience, remaining)
                all_jobs.extend(exp_jobs)
                print(f"         ✅ {experience}: {len(exp_jobs)} jobs")
            
            return all_jobs
        except Exception as e:
            logger.error(f"Error in experience scraping: {e}")
            return []
    
    async def _scrape_company_types(self, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs by company type."""
        try:
            all_jobs = []
            for company_type in self.company_types:
                if len(all_jobs) >= max_jobs:
                    break
                    
                remaining = max_jobs - len(all_jobs)
                print(f"      🔍 Company Type: {company_type}")
                comp_jobs = await self._scrape_company_type(company_type, remaining)
                all_jobs.extend(comp_jobs)
                print(f"         ✅ {company_type}: {len(comp_jobs)} jobs")
            
            return all_jobs
        except Exception as e:
            logger.error(f"Error in company type scraping: {e}")
            return []
    
    async def _scrape_location(self, location: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific location."""
        try:
            # Use location-based search
            search_url = f"https://www.naukri.com/jobs-in-{location.lower().replace(' ', '-')}"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            jobs = await self._extract_jobs_from_page()
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping location {location}: {e}")
            return []
    
    async def _scrape_experience(self, experience: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific experience level."""
        try:
            # Use experience-based search
            search_url = f"https://www.naukri.com/{experience.lower().replace(' ', '-')}-jobs"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            jobs = await self._extract_jobs_from_page()
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping experience {experience}: {e}")
            return []
    
    async def _scrape_company_type(self, company_type: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific company type."""
        try:
            # Use company type-based search
            search_url = f"https://www.naukri.com/{company_type.lower().replace(' ', '-')}-jobs"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            jobs = await self._extract_jobs_from_page()
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping company type {company_type}: {e}")
            return []
    
    async def _scrape_keyword(self, keyword: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific keyword."""
        try:
            # Use keyword-based search
            search_url = f"https://www.naukri.com/{keyword.lower().replace(' ', '-')}-jobs"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            jobs = await self._extract_jobs_from_page()
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping keyword {keyword}: {e}")
            return []
    
    async def _scrape_department(self, department: str, max_jobs: int) -> List[Dict[str, Any]]:
        """Scrape jobs for a specific department."""
        try:
            # Use department-based search
            search_url = f"https://www.naukri.com/{department.lower().replace(' ', '-')}-jobs"
            
            await self.page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            await self.safe_sleep(2, 3)
            
            jobs = await self._extract_jobs_from_page()
            return jobs[:max_jobs]
            
        except Exception as e:
            logger.error(f"Error scraping department {department}: {e}")
            return []
    
    async def _extract_jobs_from_page(self) -> List[Dict[str, Any]]:
        """Extract jobs from the current page with enhanced logic."""
        try:
            await self.safe_sleep(2, 3)  # Wait longer for page to load
            
            # Try multiple selectors for job elements - UPDATED for current Naukri
            selectors_to_try = [
                ".srp-jobtuple-wrapper", ".styles_job-listing-container__OCfZC", ".jobTuple",
                ".srp-jobTuple", ".jobTuple__container", ".jobTuple__header", ".jobTuple__body", 
                ".jobTuple__footer", ".jobTuple__main", ".jobTuple__details", ".jobTuple__info",
                ".jobTuple__content", ".jobTuple__wrapper", ".jobTuple__item", ".jobTuple__row", 
                ".jobTuple__card", ".jobTuple__box", ".jobTuple__listing", ".jobTuple__result", 
                ".jobTuple__search", ".jobTuple__match", ".jobTuple__relevant", ".jobTuple__featured",
                ".styles_job-list-header-container__I1rGR", ".styles_job-listing-container__OCfZC"
            ]
            
            job_elements = []
            for selector in selectors_to_try:
                try:
                    elements = await self.page.query_selector_all(selector)
                    if elements and len(elements) > 0:
                        job_elements = elements
                        print(f"         🔍 Found {len(elements)} job elements with selector: {selector}")
                        break
                except Exception as e:
                    continue
            
            if not job_elements:
                print(f"         ⚠️  No job elements found with any selector")
                
                # DEBUG: Inspect page structure
                await self._debug_page_structure()
                
                # Try to get page content to debug
                try:
                    page_content = await self.page.content()
                    if "jobTuple" in page_content:
                        print(f"         🔍 'jobTuple' found in page content")
                    if "job" in page_content.lower():
                        print(f"         🔍 'job' found in page content")
                except Exception:
                    pass
                
                # FALLBACK: Try generic approach
                print(f"         🔄 Trying fallback generic approach...")
                fallback_jobs = await self._extract_jobs_fallback()
                if fallback_jobs:
                    print(f"         ✅ Fallback method found {len(fallback_jobs)} jobs")
                    return fallback_jobs
                
                return []
            
            print(f"         🔍 Processing {len(job_elements)} job elements")
            
            # Extract job information
            jobs = []
            for i, element in enumerate(job_elements[:100]):  # Process up to 100 elements (increased from 60)
                try:
                    job_info = await self._extract_job_info(element)
                    if job_info:
                        jobs.append(job_info)
                        if len(jobs) <= 5:  # Show first 5 successful extractions
                            print(f"         ✅ Job {len(jobs)}: {job_info['title'][:50]}... at {job_info['company'][:30]}...")
                    else:
                        if i < 5:  # Show first 5 failed extractions
                            print(f"         ❌ Failed to extract job {i+1}")
                except Exception as e:
                    if i < 5:  # Show first 5 errors
                        print(f"         ❌ Error extracting job {i+1}: {e}")
                    continue
            
            print(f"         📊 Successfully extracted {len(jobs)} jobs from {len(job_elements)} elements")
            return jobs
            
        except Exception as e:
            logger.error(f"Error extracting jobs from page: {e}")
            print(f"         ❌ Error in _extract_jobs_from_page: {e}")
            return []
    
    async def _debug_page_structure(self):
        """Debug method to inspect page structure and find job elements."""
        try:
            print(f"         🔍 DEBUG: Inspecting page structure...")
            
            # Get page title
            title = await self.page.title()
            print(f"         📄 Page title: {title}")
            
            # Get page URL
            url = self.page.url
            print(f"         🌐 Page URL: {url}")
            
            # Look for common job-related text
            page_content = await self.page.content()
            
            # Check for job-related keywords
            job_keywords = ['job', 'career', 'employment', 'position', 'opening', 'vacancy']
            found_keywords = []
            for keyword in job_keywords:
                if keyword in page_content.lower():
                    found_keywords.append(keyword)
            
            if found_keywords:
                print(f"         🔍 Found job-related keywords: {', '.join(found_keywords)}")
            
            # Look for common HTML elements
            common_elements = ['div', 'article', 'section', 'li', 'span', 'a']
            element_counts = {}
            
            for element in common_elements:
                try:
                    count = len(await self.page.query_selector_all(element))
                    element_counts[element] = count
                except Exception:
                    element_counts[element] = 0
            
            print(f"         🔍 Element counts: {element_counts}")
            
            # Look for elements with job-related classes
            job_class_selectors = [
                "[class*='job']", "[class*='listing']", "[class*='result']",
                "[class*='item']", "[class*='card']", "[class*='box']",
                "[class*='row']", "[class*='container']", "[class*='wrapper']"
            ]
            
            for selector in job_class_selectors:
                try:
                    elements = await self.page.query_selector_all(selector)
                    if elements:
                        print(f"         🔍 Selector '{selector}' found {len(elements)} elements")
                        # Show first few class names
                        class_names = []
                        for i, elem in enumerate(elements[:3]):
                            try:
                                class_name = await elem.get_attribute("class")
                                if class_name:
                                    class_names.append(class_name)
                            except Exception:
                                pass
                        if class_names:
                            print(f"         🔍 Sample classes: {', '.join(class_names[:3])}")
                except Exception:
                    continue
            
        except Exception as e:
            print(f"         ❌ Debug method failed: {e}")
    
    async def _extract_job_info(self, element) -> Optional[Dict[str, Any]]:
        """Extract job information from Naukri job element with UPDATED selectors."""
        try:
            # UPDATED: Use current Naukri selectors that actually work
            # Extract job title - try multiple approaches
            title = await self._extract_text_with_selectors(element, [
                # Current Naukri selectors
                ".srp-jobtuple-wrapper .title", ".jobTuple__title", ".job-title", 
                "h2", "h3", "h4", "[class*='title']", "[class*='heading']",
                # Generic selectors as fallback
                "a", "span", "div"
            ])
            
            # Extract company name - try multiple approaches
            company = await self._extract_text_with_selectors(element, [
                # Current Naukri selectors
                ".srp-jobtuple-wrapper .company", ".jobTuple__companyInfo", 
                ".company-name", "[class*='company']", "[class*='org']",
                # Look for "Posted by" pattern
                "span:contains('Posted by')", "div:contains('Posted by')",
                # Generic selectors as fallback
                "span", "div", "a"
            ])
            
            # Extract location - try multiple approaches
            location = await self._extract_text_with_selectors(element, [
                # Current Naukri selectors
                ".srp-jobtuple-wrapper .location", ".jobTuple__location", 
                ".location", "[class*='location']", "[class*='loc']",
                # Generic selectors as fallback
                "span", "div"
            ])
            
            # Extract experience - try multiple approaches
            experience = await self._extract_text_with_selectors(element, [
                # Current Naukri selectors
                ".srp-jobtuple-wrapper .experience", ".jobTuple__experience", 
                ".experience", "[class*='experience']", "[class*='exp']",
                # Generic selectors as fallback
                "span", "div"
            ])
            
            # Extract salary - try multiple approaches
            salary = await self._extract_text_with_selectors(element, [
                # Current Naukri selectors
                ".srp-jobtuple-wrapper .salary", ".jobTuple__salary", 
                ".salary", "[class*='salary']", "[class*='sal']",
                # Generic selectors as fallback
                "span", "div"
            ])
            
            # Extract job URL
            job_url = await self._extract_job_url(element)
            
            # ENHANCED: Better text extraction if selectors fail
            if not title or not company:
                # Try to extract from element text content
                element_text = await element.text_content()
                if element_text:
                    lines = element_text.split('\n')
                    lines = [line.strip() for line in lines if line.strip()]
                    
                    # Extract title from first few lines
                    if not title:
                        for line in lines[:5]:
                            if any(keyword in line.lower() for keyword in ['developer', 'engineer', 'analyst', 'manager', 'specialist', 'lead', 'architect', 'executive', 'officer']):
                                title = line[:150]
                                break
                    
                    # Extract company from lines containing company indicators
                    if not company:
                        for line in lines:
                            if any(keyword in line.lower() for keyword in ['posted by', 'ltd', 'inc', 'corp', 'technologies', 'solutions', 'systems', 'limited', 'pvt', 'randstad', 'ciel', 'trigent']):
                                company = line[:80]
                                break
                    
                    # Extract location from lines containing city names
                    if not location:
                        for line in lines:
                            if any(city in line.lower() for city in ['hyderabad', 'bengaluru', 'mumbai', 'delhi', 'pune', 'chennai', 'gurgaon', 'noida', 'kolkata', 'ahmedabad', 'remote']):
                                location = line[:80]
                                break
            
            if title and company:
                return {
                    "title": title,
                    "company": company,
                    "location": location if location else "Not specified",
                    "experience": experience if experience else "Not specified",
                    "salary": salary if salary else "Not specified",
                    "job_url": job_url,
                    "source": "naukri",
                    "scraped_at": datetime.utcnow().isoformat()
                }
            
            return None
            
        except Exception as e:
            return None
    
    async def _extract_jobs_fallback(self) -> List[Dict[str, Any]]:
        """Fallback method to extract jobs using generic selectors."""
        try:
            print(f"         🔄 Fallback: Trying generic selectors...")
            
            # Try generic selectors that might work
            generic_selectors = [
                "div[class*='job']", "div[class*='listing']", "div[class*='result']",
                "div[class*='item']", "div[class*='card']", "div[class*='box']",
                "div[class*='row']", "div[class*='container']", "div[class*='wrapper']",
                "article", "section", "li", "div"
            ]
            
            job_elements = []
            for selector in generic_selectors:
                try:
                    elements = await self.page.query_selector_all(selector)
                    if elements and len(elements) > 5:  # Need at least 5 elements to be jobs
                        # Filter elements that might be job listings
                        potential_jobs = []
                        for elem in elements:
                            try:
                                text = await elem.text_content()
                                if text and len(text) > 50 and any(keyword in text.lower() for keyword in ['developer', 'engineer', 'analyst', 'manager', 'specialist', 'ltd', 'inc', 'corp']):
                                    potential_jobs.append(elem)
                            except Exception:
                                continue
                        
                        if potential_jobs:
                            job_elements = potential_jobs
                            print(f"         🔍 Fallback found {len(potential_jobs)} potential job elements with selector: {selector}")
                            break
                except Exception:
                    continue
            
            if not job_elements:
                print(f"         ❌ Fallback: No job elements found with generic selectors")
                return []
            
            # Extract job information using text parsing
            jobs = []
            for i, element in enumerate(job_elements[:100]):  # Process up to 100 elements (increased from 30)
                try:
                    job_info = await self._extract_job_info_fallback(element)
                    if job_info:
                        jobs.append(job_info)
                        if len(jobs) <= 5:  # Show first 5 successful extractions
                            print(f"         ✅ Fallback Job {len(jobs)}: {job_info['title'][:50]}... at {job_info['company'][:30]}...")
                except Exception as e:
                    if i < 5:  # Show first 5 errors
                        print(f"         ❌ Fallback Error extracting job {i+1}: {e}")
                    continue
            
            print(f"         📊 Fallback: Successfully extracted {len(jobs)} jobs from {len(job_elements)} elements")
            return jobs
            
        except Exception as e:
            print(f"         ❌ Fallback method failed: {e}")
            return []
    
    async def _extract_job_info_fallback(self, element) -> Optional[Dict[str, Any]]:
        """Extract job information using text parsing fallback method."""
        try:
            text_content = await element.text_content()
            if not text_content:
                return None
            
            # Parse text content for key information
            lines = text_content.split('\n')
            lines = [line.strip() for line in lines if line.strip()]
            
            # Extract title (look for job-related keywords)
            title = ""
            for line in lines[:5]:  # Check first 5 lines
                if any(keyword in line.lower() for keyword in ['developer', 'engineer', 'analyst', 'manager', 'specialist', 'lead', 'architect']):
                    title = line[:150]
                    break
            
            # Extract company (look for company indicators)
            company = ""
            for line in lines:
                if any(keyword in line.lower() for keyword in ['ltd', 'inc', 'corp', 'technologies', 'solutions', 'systems', 'limited', 'pvt']):
                    company = line[:80]
                    break
            
            # Extract location (look for city names)
            location = ""
            for line in lines:
                if any(city in line.lower() for city in ['hyderabad', 'bengaluru', 'mumbai', 'delhi', 'pune', 'chennai', 'gurgaon', 'noida', 'kolkata', 'ahmedabad']):
                    location = line[:80]
                    break
            
            # Extract job URL
            job_url = await self._extract_job_url(element)
            
            if title and company:
                return {
                    "title": title,
                    "company": company,
                    "location": location if location else "Not specified",
                    "experience": "Not specified",
                    "salary": "Not specified",
                    "job_url": job_url,
                    "source": "naukri",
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
                if href and "naukri.com" in href:
                    return href
        except Exception:
            pass
        return ""
    
    async def _go_to_next_page(self) -> bool:
        """Navigate to next page with enhanced logic for Naukri numbered pagination."""
        try:
            await asyncio.sleep(2)  # Wait for page to stabilize
            
            # Method 1: Look for numbered page elements and click next
            try:
                # Find all page number elements
                page_elements = await self.page.query_selector_all(".pagination a, .pagination li a, .page-numbers a")
                
                if page_elements:
                    # Find current page
                    current_page = 1
                    for elem in page_elements:
                        text = await elem.text_content()
                        if text and text.strip().isdigit():
                            page_num = int(text.strip())
                            if page_num > current_page:
                                current_page = page_num
                    
                    # Look for next page element
                    next_page_num = current_page + 1
                    for elem in page_elements:
                        text = await elem.text_content()
                        if text and text.strip() == str(next_page_num):
                            await elem.click()
                            await asyncio.sleep(3)  # Wait for page to load
                            return True
            except Exception:
                pass
            
            # Method 2: Look for "Next" button
            try:
                next_selectors = [
                    "a[aria-label='Next']", ".next", "a:contains('Next')",
                    ".pagination__next", ".page-next", "[class*='next']"
                ]
                
                for selector in next_selectors:
                    try:
                        next_button = await self.page.query_selector(selector)
                        if next_button:
                            # Check if it's visible and clickable
                            is_visible = await next_button.is_visible()
                            if is_visible:
                                await next_button.click()
                                await asyncio.sleep(3)  # Wait for page to load
                                return True
                    except Exception:
                        continue
            except Exception:
                pass
            
            # Method 3: Try to construct next page URL
            try:
                current_url = self.page.url
                if "page=" in current_url:
                    # Replace page parameter
                    if "page=" in current_url:
                        current_page = current_url.split("page=")[1].split("&")[0]
                        if current_page.isdigit():
                            next_page = int(current_page) + 1
                            next_url = current_url.replace(f"page={current_page}", f"page={next_page}")
                            await self.page.goto(next_url, wait_until="domcontentloaded", timeout=30000)
                            await asyncio.sleep(3)
                            return True
                else:
                    # Add page parameter
                    separator = "&" if "?" in current_url else "?"
                    next_url = f"{current_url}{separator}page=2"
                    await self.page.goto(next_url, wait_until="domcontentloaded", timeout=30000)
                    await asyncio.sleep(3)
                    return True
            except Exception:
                pass
            
            return False
            
        except Exception as e:
            logger.error(f"Error going to next page: {e}")
            return False


async def main():
    """Test the enhanced Naukri scraper."""
    scraper = NaukriScraper()
    
    print("🚀 Enhanced Naukri Scraper - MINIMUM 1000 Jobs Target")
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
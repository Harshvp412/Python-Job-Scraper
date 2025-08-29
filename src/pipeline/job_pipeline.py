#!/usr/bin/env python3
"""Main job scraping pipeline that orchestrates Naukri and LinkedIn scrapers."""

import asyncio
import json
import time
from datetime import datetime
from typing import List, Dict, Any
from loguru import logger

# Conditional imports to handle both module and direct execution
try:
    from ..scrapers.naukri_scraper import NaukriScraper
    from ..scrapers.linkedin_scraper import LinkedInScraper
    from ..core.database import DatabaseManager
    from ..core.models import Job
except ImportError:
    # When running directly, use absolute imports
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
    from scrapers.naukri_scraper import NaukriScraper
    from scrapers.linkedin_scraper import LinkedInScraper
    from core.database import DatabaseManager
    from core.models import Job


class JobScrapingPipeline:
    """Main pipeline for scraping jobs from multiple platforms."""
    
    def __init__(self):
        self.naukri_scraper = NaukriScraper()
        self.linkedin_scraper = LinkedInScraper()
        self.db_manager = DatabaseManager()
        
        print("🚀 Enhanced Comprehensive Job Scraping Pipeline")
        print("🎯 Target: 1000+ jobs from Naukri + 1000+ jobs from LinkedIn")
        print("📊 Strategy: Using ALL available filters (categories, locations, departments, experience, industries)")
        print("=" * 80)
    
    async def run_pipeline(self, target_jobs_per_platform: int = 1000):
        """Run the comprehensive pipeline to get target jobs from each platform."""
        start_time = time.time()
        
        try:
            # Connect to database
            await self.db_manager.connect()
            print("✅ Connected to MongoDB: job_scraper")
            
            # Create database indexes for better performance
            await self._create_database_indexes()
            
            # Setup scrapers (IMPORTANT: This was missing!)
            print("🔧 Setting up scrapers...")
            await self.naukri_scraper.setup_browser(headless=False)  # Make browser visible for debugging
            await self.linkedin_scraper.setup_browser(headless=False)  # Make browser visible for debugging
            print("✅ Scrapers setup complete")
            
            # Phase 1: Scrape from Naukri using comprehensive filtering
            print(f"\n📊 Phase 1: Scraping from Naukri")
            print(f"🎯 Target: {target_jobs_per_platform} jobs from Naukri")
            print("🔍 Using Naukri's comprehensive filters:")
            print("   • Popular categories (IT, Software, Engineering, Data Science, etc.)")
            print("   • Location-based (Delhi, Mumbai, Bangalore, Hyderabad, etc.)")
            print("   • Department-based (Engineering, IT, Sales, Marketing, etc.)")
            print("   • Experience levels (Fresher, Entry, Mid, Senior, etc.)")
            print("   • Company types (MNC, Startup, Product, Service, etc.)")
            print()
            
            naukri_jobs = await self._scrape_naukri_jobs(target_jobs_per_platform)
            print(f"✅ Scraped {len(naukri_jobs)} jobs from Naukri")
            
            # Phase 2: Scrape from LinkedIn using comprehensive filtering
            print(f"\n📊 Phase 2: Scraping from LinkedIn")
            print(f"🎯 Target: {target_jobs_per_platform} jobs from LinkedIn")
            print("🔍 Using LinkedIn's comprehensive filters:")
            print("   • Technology roles (Python, Java, React, Full Stack, DevOps, etc.)")
            print("   • Business roles (Analyst, Manager, Consultant, etc.)")
            print("   • Location-based (India, Delhi, Mumbai, Bangalore, Remote, etc.)")
            print("   • Experience levels (Entry, Associate, Mid-Senior, Senior, Executive)")
            print("   • Industry filters (Technology, Finance, Healthcare, Manufacturing, etc.)")
            print("   • Job types (Full-time, Part-time, Contract, Internship)")
            print()
            
            linkedin_jobs = await self._scrape_linkedin_jobs(target_jobs_per_platform)
            print(f"✅ Scraped {len(linkedin_jobs)} jobs from LinkedIn")
            
            # Combine all jobs
            all_jobs = naukri_jobs + linkedin_jobs
            print(f"\n🎉 Total jobs scraped: {len(all_jobs)}")
            print(f"   ├─ Naukri: {len(naukri_jobs)}")
            print(f"   └─ LinkedIn: {len(linkedin_jobs)}")
            
            # Phase 3: Save to database with proper validation
            print(f"\n📊 Phase 3: Saving to Database")
            print("=" * 60)
            saved_count = await self._save_jobs_to_database(all_jobs)
            
            # Generate comprehensive report
            await self._generate_report(naukri_jobs, linkedin_jobs, saved_count, start_time)
            
            return {
                "naukri_jobs": len(naukri_jobs),
                "linkedin_jobs": len(linkedin_jobs),
                "total_scraped": len(all_jobs),
                "saved_to_db": saved_count
            }
            
        except Exception as e:
            print(f"❌ Pipeline failed: {e}")
            return None
        finally:
            # Cleanup scrapers
            try:
                await self.naukri_scraper.cleanup()
                await self.linkedin_scraper.cleanup()
                print("✅ Scrapers cleaned up")
            except Exception as e:
                print(f"⚠️  Warning: Error during scraper cleanup: {e}")
            
            await self.db_manager.disconnect()
            print("✅ Disconnected from MongoDB")
    
    async def _create_database_indexes(self):
        """Create necessary database indexes for better performance."""
        try:
            # Create indexes for better performance
            await self.db_manager.jobs_collection.create_index("source")
            await self.db_manager.jobs_collection.create_index("company")
            await self.db_manager.jobs_collection.create_index("location")
            await self.db_manager.jobs_collection.create_index("scraped_at")
            print("✅ Database indexes created successfully")
        except Exception as e:
            print(f"⚠️  Warning: Could not create indexes: {e}")
    
    async def _scrape_naukri_jobs(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape Naukri jobs to guarantee minimum target."""
        print(f"🎯 Target: MINIMUM {target_count} Naukri jobs")
        print(f"⚡ Using: Enhanced Naukri Scraper (RESULTS FOCUSED)")
        
        try:
            jobs = await self.naukri_scraper.scrape_jobs(target_count)
            
            print(f"✅ Naukri scraping completed: {len(jobs)} jobs")
            if len(jobs) >= target_count:
                print(f"🎉 SUCCESS: Target of minimum {target_count} jobs achieved!")
            else:
                print(f"⚠️  Target not met: {len(jobs)}/{target_count} jobs")
            
            return jobs
            
        except Exception as e:
            print(f"❌ Naukri scraping failed: {e}")
            return []
    
    async def _scrape_linkedin_jobs(self, target_count: int) -> List[Dict[str, Any]]:
        """Scrape LinkedIn jobs to guarantee minimum target."""
        print(f"🎯 Target: MINIMUM {target_count} LinkedIn jobs")
        print(f"⚡ Using: Enhanced LinkedIn Scraper (RESULTS FOCUSED)")
        
        try:
            jobs = await self.linkedin_scraper.scrape_jobs(target_count)
            
            print(f"✅ LinkedIn scraping completed: {len(jobs)} jobs")
            if len(jobs) >= target_count:
                print(f"🎉 SUCCESS: Target of minimum {target_count} jobs achieved!")
            else:
                print(f"⚠️  Target not met: {len(jobs)}/{target_count} jobs")
            
            return jobs
            
        except Exception as e:
            print(f"❌ LinkedIn scraping failed: {e}")
            return []
    
    async def _save_jobs_to_database(self, jobs: List[Dict[str, Any]]) -> int:
        """Save scraped jobs to the database with proper validation and cleaning."""
        print(f"💾 Saving {len(jobs)} jobs to database...")
        
        saved_count = 0
        failed_count = 0
        
        for i, job_data in enumerate(jobs, 1):
            try:
                # Clean and validate job data to fit database constraints
                cleaned_job = self._clean_job_data(job_data)
                
                if cleaned_job:
                    # Convert to Job model
                    job = Job(**cleaned_job)
                    
                    # Insert into database
                    await self.db_manager.jobs_collection.insert_one(job.dict())
                    saved_count += 1
                    
                    if saved_count % 50 == 0:
                        print(f"   💾 Saved {saved_count} jobs...")
                else:
                    failed_count += 1
                    
            except Exception as e:
                failed_count += 1
                if failed_count <= 5:  # Only show first 5 failures
                    print(f"   ⚠️  Failed to save job {i}: {e}")
                continue
        
        print(f"✅ Successfully saved {saved_count} jobs to database")
        if failed_count > 0:
            print(f"⚠️  Failed to save {failed_count} jobs")
        
        return saved_count
    
    def _clean_job_data(self, job_data: Dict[str, Any]) -> Dict[str, Any]:
        """Clean and validate job data to fit database constraints."""
        try:
            cleaned = {}
            
            # Clean title (max 200 chars)
            title = job_data.get('title', '')
            cleaned['title'] = title[:200] if title else 'Not specified'
            
            # Clean company (max 100 chars)
            company = job_data.get('company', '')
            cleaned['company'] = company[:100] if company else 'Not specified'
            
            # Clean location (max 100 chars)
            location = job_data.get('location', '')
            cleaned['location'] = location[:100] if location else 'Not specified'
            
            # Clean experience (max 100 chars)
            experience = job_data.get('experience', '')
            cleaned['experience'] = experience[:100] if experience else 'Not specified'
            
            # Clean salary (max 100 chars)
            salary = job_data.get('salary', '')
            cleaned['salary'] = salary[:100] if salary else 'Not specified'
            
            # Clean skills
            skills = job_data.get('skills', [])
            if isinstance(skills, str):
                skills = [skills]
            cleaned['skills'] = skills[:10] if skills else []  # Limit to 10 skills
            
            # Clean posted date (max 100 chars)
            posted_date = job_data.get('posted_date', '')
            cleaned['posted_date'] = posted_date[:100] if posted_date else 'Not specified'
            
            # Clean job URL
            job_url = job_data.get('job_url', '')
            cleaned['job_url'] = job_url if job_url else 'Not specified'
            
            # Add other fields
            cleaned['source'] = job_data.get('source', 'unknown')
            cleaned['scraped_at'] = job_data.get('scraped_at', datetime.utcnow().isoformat())
            
            # Validate required fields
            if cleaned['title'] == 'Not specified' or cleaned['company'] == 'Not specified':
                return None
            
            return cleaned
            
        except Exception as e:
            return None
    
    async def _generate_report(self, naukri_jobs: List[Dict], linkedin_jobs: List[Dict], 
                              saved_count: int, start_time: float):
        """Generate a comprehensive scraping report."""
        duration = time.time() - start_time
        
        print(f"\n============================================================")
        print(f"📊 COMPREHENSIVE JOB SCRAPING REPORT")
        print(f"============================================================")
        print(f"🎯 Target Jobs per Platform: {1000}")
        print(f"📊 Scraped Jobs: {len(naukri_jobs) + len(linkedin_jobs)}")
        print(f"   ├─ Naukri: {len(naukri_jobs)}")
        print(f"   └─ LinkedIn: {len(linkedin_jobs)}")
        print(f"💾 Saved to DB: {saved_count}")
        print(f"⏱️  Duration: {duration:.2f} seconds")
        print(f"🚀 Rate: {(len(naukri_jobs) + len(linkedin_jobs)) / duration:.2f} jobs/second")
        
        # Naukri breakdown
        if naukri_jobs:
            print(f"\n📊 Naukri Breakdown:")
            naukri_companies = set(job.get('company', '') for job in naukri_jobs if job.get('company'))
            naukri_locations = set(job.get('location', '') for job in naukri_jobs if job.get('location'))
            print(f"   • Companies: {len(naukri_companies)} unique")
            print(f"   • Locations: {len(naukri_locations)} unique")
            print(f"   • Sample companies: {', '.join(list(naukri_companies)[:5])}")
        
        # LinkedIn breakdown
        if linkedin_jobs:
            print(f"\n📊 LinkedIn Breakdown:")
            linkedin_companies = set(job.get('company', '') for job in linkedin_jobs if job.get('company'))
            linkedin_locations = set(job.get('location', '') for job in linkedin_jobs if job.get('location'))
            print(f"   • Sample companies: {', '.join(list(linkedin_companies)[:5])}")
        
        # Database statistics
        try:
            total_jobs_in_db = await self.db_manager.jobs_collection.count_documents({})
            unique_companies = len(await self.db_manager.jobs_collection.distinct("company"))
            unique_locations = len(await self.db_manager.jobs_collection.distinct("location"))
            
            print(f"\n📈 Database Statistics:")
            print(f"   Total jobs in DB: {total_jobs_in_db}")
            print(f"   Unique companies: {unique_companies}")
            print(f"   Unique locations: {unique_locations}")
            
        except Exception as e:
            print(f"   ⚠️  Could not get database statistics: {e}")
        
        # Save report to file
        report_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "target_jobs_per_platform": 1000,
            "naukri_jobs_scraped": len(naukri_jobs),
            "linkedin_jobs_scraped": len(linkedin_jobs),
            "total_jobs_scraped": len(naukri_jobs) + len(linkedin_jobs),
            "jobs_saved_to_db": saved_count,
            "duration_seconds": duration,
            "rate_jobs_per_second": (len(naukri_jobs) + len(linkedin_jobs)) / duration,
            "naukri_sample_companies": list(set(job.get('company', '') for job in naukri_jobs if job.get('company')))[:10],
            "linkedin_sample_companies": list(set(job.get('company', '') for job in linkedin_jobs if job.get('company')))[:10]
        }
        
        try:
            with open("scraping_report.json", "w") as f:
                json.dump(report_data, f, indent=2)
            print(f"\n📄 Report saved to: scraping_report.json")
        except Exception as e:
            print(f"⚠️  Could not save report: {e}")


async def main():
    """Run the enhanced comprehensive pipeline."""
    pipeline = JobScrapingPipeline()
    
    print("🚀 Enhanced Comprehensive Job Scraping Pipeline")
    print("This will use ALL available filters to get 1000+ jobs from each platform")
    print("The jobs will be scraped, saved to database, and available via APIs")
    print()
    
    # Get user confirmation
    response = input("Do you want to proceed with scraping 1000+ jobs from each platform? (y/N): ")
    if response.lower() != 'y':
        print("❌ Pipeline cancelled by user")
        return
    
    print("\n🚀 Starting Enhanced Comprehensive Job Scraping Pipeline")
    print("Target: 1000+ jobs from Naukri + 1000+ jobs from LinkedIn")
    print("Strategy: Using comprehensive filtering (categories, locations, departments, experience, industries)")
    print("=" * 80)
    
    # Run the pipeline
    results = await pipeline.run_pipeline(target_jobs_per_platform=1000)
    
    if results:
        print(f"\n🎉 Enhanced Pipeline Completed Successfully!")
        print(f"📊 Final Results:")
        print(f"   • Naukri: {results['naukri_jobs']} jobs")
        print(f"   • LinkedIn: {results['linkedin_jobs']} jobs")
        print(f"   • Total Scraped: {results['total_scraped']} jobs")
        print(f"   • Saved to DB: {results['saved_to_db']} jobs")
        
        print(f"\n🚀 Next Steps:")
        print(f"1. Start the API server: python -m job_scraper.cli serve --host 127.0.0.1 --port 8001")
        print(f"2. Test the APIs:")
        print(f"   • GET /jobs - View all scraped jobs")
        print(f"   • GET /companies - View unique companies")
        print(f"   • GET /locations - View unique locations")
        print(f"   • GET /stats - View scraping statistics")
        print(f"3. The scraped jobs are now available in your database and APIs!")
    else:
        print("❌ Enhanced Pipeline failed")


if __name__ == "__main__":
    asyncio.run(main())

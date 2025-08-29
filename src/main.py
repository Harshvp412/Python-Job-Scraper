#!/usr/bin/env python3
"""Main entry point for the job scraping pipeline."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

from pipeline.job_pipeline import JobScrapingPipeline


async def main():
    """Main entry point for the job scraping pipeline."""
    print("🚀 Job Scraping Pipeline - Main Entry Point")
    print("=" * 60)
    
    # Check if running from correct directory
    if not os.path.exists("requirements.txt"):
        print("❌ Error: Please run this script from the project root directory")
        print("   Expected: Python-Job-Scraper/")
        print("   Current: ", os.getcwd())
        return
    
    # Initialize pipeline
    pipeline = JobScrapingPipeline()
    
    try:
        # Run the pipeline
        results = await pipeline.run_pipeline(target_jobs_per_platform=1000)
        
        if results:
            print(f"\n🎉 Pipeline Completed Successfully!")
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
            print("❌ Pipeline failed")
            
    except KeyboardInterrupt:
        print("\n⚠️  Pipeline interrupted by user")
    except Exception as e:
        print(f"\n❌ Pipeline failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())

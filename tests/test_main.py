#!/usr/bin/env python3
"""Main test suite for the Job Scraper application."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

# Add parent directory to Python path for config imports
parent_path = Path(__file__).parent.parent
sys.path.insert(0, str(parent_path))


class JobScraperTestSuite:
    """Comprehensive test suite for the Job Scraper application."""
    
    def __init__(self):
        self.results = {}
        self.test_count = 0
        self.passed_count = 0
    
    def print_header(self, title):
        """Print a formatted header."""
        print(f"\n{'='*60}")
        print(f"🧪 {title}")
        print(f"{'='*60}")
    
    def print_section(self, title):
        """Print a formatted section."""
        print(f"\n📋 {title}")
        print("-" * 40)
    
    def print_status(self, message, status="✅"):
        """Print a status message."""
        print(f"{status} {message}")
    
    async def test_system_setup(self):
        """Test 1: System Setup and Dependencies."""
        self.print_section("Test 1: System Setup and Dependencies")
        
        try:
            # Test dependencies
            import playwright
            self.print_status("Playwright available")
            
            import motor
            self.print_status("Motor (MongoDB) available")
            
            import fastapi
            self.print_status("FastAPI available")
            
            import pydantic
            self.print_status("Pydantic available")
            
            # Test file structure
            required_files = [
                "src/main.py",
                "src/core/database.py",
                "src/core/models.py",
                "src/scrapers/naukri_scraper.py",
                "src/scrapers/linkedin_scraper.py",
                "src/pipeline/job_pipeline.py",
                "src/utils/helpers.py",
                "config/settings.py",
                "requirements.txt"
            ]
            
            all_files_exist = True
            for file_path in required_files:
                if Path(file_path).exists():
                    self.print_status(f"{file_path} exists")
                else:
                    self.print_status(f"{file_path} missing", "❌")
                    all_files_exist = False
            
            self.test_count += 1
            if all_files_exist:
                self.passed_count += 1
                self.results["system_setup"] = True
                return True
            else:
                self.results["system_setup"] = False
                return False
                
        except Exception as e:
            self.print_status(f"System setup test failed: {e}", "❌")
            self.test_count += 1
            self.results["system_setup"] = False
            return False
    
    async def test_module_imports(self):
        """Test 2: Module Imports."""
        self.print_section("Test 2: Module Imports")
        
        try:
            # Test core modules - using relative imports from src
            from core.database import DatabaseManager
            self.print_status("DatabaseManager imported successfully")
            
            from core.models import Job
            self.print_status("Job model imported successfully")
            
            # Test scrapers
            from scrapers.naukri_scraper import NaukriScraper
            self.print_status("NaukriScraper imported successfully")
            
            from scrapers.linkedin_scraper import LinkedInScraper
            self.print_status("LinkedInScraper imported successfully")
            
            # Test pipeline
            from pipeline.job_pipeline import JobScrapingPipeline
            self.print_status("JobScrapingPipeline imported successfully")
            
            # Test utils
            from utils.helpers import clean_text
            self.print_status("Helper functions imported successfully")
            
            # Test config
            from config.settings import settings
            self.print_status("Configuration settings imported successfully")
            
            self.test_count += 1
            self.passed_count += 1
            self.results["module_imports"] = True
            return True
            
        except ImportError as e:
            self.print_status(f"Import failed: {e}", "❌")
            self.test_count += 1
            self.results["module_imports"] = False
            return False
    
    async def test_database_connection(self):
        """Test 3: Database Connection."""
        self.print_section("Test 3: Database Connection")
        
        try:
            from core.database import DatabaseManager
            
            db_manager = DatabaseManager()
            await db_manager.connect()
            self.print_status("MongoDB connection successful")
            
            # Test basic operations
            stats = await db_manager.get_database_stats()
            self.print_status("Database operations working")
            
            await db_manager.disconnect()
            self.print_status("Database connection closed")
            
            self.test_count += 1
            self.passed_count += 1
            self.results["database_connection"] = True
            return True
            
        except Exception as e:
            self.print_status(f"Database test failed: {e}", "❌")
            self.test_count += 1
            self.results["database_connection"] = False
            return False
    
    async def test_scraper_initialization(self):
        """Test 4: Scraper Initialization."""
        self.print_section("Test 4: Scraper Initialization")
        
        try:
            # Test Naukri scraper
            from scrapers.naukri_scraper import NaukriScraper
            naukri_scraper = NaukriScraper()
            self.print_status("Naukri scraper initialized")
            
            # Test LinkedIn scraper
            from scrapers.linkedin_scraper import LinkedInScraper
            linkedin_scraper = LinkedInScraper()
            self.print_status("LinkedIn scraper initialized")
            
            self.test_count += 1
            self.passed_count += 1
            self.results["scraper_initialization"] = True
            return True
            
        except Exception as e:
            self.print_status(f"Scraper initialization failed: {e}", "❌")
            self.test_count += 1
            self.results["scraper_initialization"] = False
            return False
    
    async def test_pipeline_initialization(self):
        """Test 5: Pipeline Initialization."""
        self.print_section("Test 5: Pipeline Initialization")
        
        try:
            from pipeline.job_pipeline import JobScrapingPipeline
            
            pipeline = JobScrapingPipeline()
            self.print_status("Pipeline initialized successfully")
            
            self.test_count += 1
            self.passed_count += 1
            self.results["pipeline_initialization"] = True
            return True
            
        except Exception as e:
            self.print_status(f"Pipeline test failed: {e}", "❌")
            self.test_count += 1
            self.results["pipeline_initialization"] = False
            return False
    
    async def test_naukri_scraper_functionality(self):
        """Test 6: Naukri Scraper Functionality (Comprehensive Test)."""
        self.print_section("Test 6: Naukri Scraper Functionality")
        
        try:
            from scrapers.naukri_scraper import NaukriScraper
            
            # Create fresh scraper instance
            scraper = NaukriScraper()
            await scraper.setup_browser(headless=False)  # Make browser visible for monitoring
            
            self.print_status("Scraper browser setup successful")
            
            # Test with larger target (100 jobs) for comprehensive testing
            jobs = await scraper.scrape_jobs(target_count=100)
            
            await scraper.cleanup()
            
            if len(jobs) >= 50:  # Require at least 50 jobs for comprehensive test
                self.print_status(f"Successfully scraped {len(jobs)} jobs (target: 100)")
                self.print_status(f"Sample job: {jobs[0]['title'][:50]}...")
                self.test_count += 1
                self.passed_count += 1
                self.results["naukri_functionality"] = True
                return True
            elif len(jobs) > 0:
                self.print_status(f"Partially successful: {len(jobs)} jobs scraped (target: 100)", "⚠️")
                self.test_count += 1
                self.results["naukri_functionality"] = False
                return False
            else:
                self.print_status("No jobs scraped", "❌")
                self.test_count += 1
                self.results["naukri_functionality"] = False
                return False
                
        except Exception as e:
            self.print_status(f"Naukri functionality test failed: {e}", "❌")
            self.test_count += 1
            self.results["naukri_functionality"] = False
            return False
    
    async def test_linkedin_scraper_functionality(self):
        """Test 7: LinkedIn Scraper Functionality (Comprehensive Test)."""
        self.print_section("Test 7: LinkedIn Scraper Functionality")
        
        try:
            from scrapers.linkedin_scraper import LinkedInScraper
            
            # Create fresh scraper instance
            scraper = LinkedInScraper()
            await scraper.setup_browser(headless=False)  # Make browser visible for monitoring
            
            self.print_status("Scraper browser setup successful")
            
            # Test with larger target (100 jobs) for comprehensive testing
            jobs = await scraper.scrape_jobs(target_count=100)
            
            await scraper.cleanup()
            
            if len(jobs) >= 50:  # Require at least 50 jobs for comprehensive test
                self.print_status(f"Successfully scraped {len(jobs)} jobs (target: 100)")
                self.print_status(f"Sample job: {jobs[0]['title'][:50]}...")
                self.test_count += 1
                self.passed_count += 1
                self.results["linkedin_functionality"] = True
                return True
            elif len(jobs) > 0:
                self.print_status(f"Partially successful: {len(jobs)} jobs scraped (target: 100)", "⚠️")
                self.test_count += 1
                self.results["linkedin_functionality"] = False
                return False
            else:
                self.print_status("No jobs scraped", "❌")
                self.test_count += 1
                self.results["linkedin_functionality"] = False
                return False
                
        except Exception as e:
            self.print_status(f"LinkedIn functionality test failed: {e}", "❌")
            self.test_count += 1
            self.results["linkedin_functionality"] = False
            return False
    
    async def run_all_tests(self):
        """Run all tests in the suite."""
        self.print_header("Job Scraper - Comprehensive Test Suite")
        
        print("This test suite will verify all components of the Job Scraper setup.")
        print("Make sure you have:")
        print("1. Virtual environment activated")
        print("2. Dependencies installed (pip install -r requirements.txt)")
        print("3. MongoDB running (optional for full test)")
        print("4. Note: Tests will scrape 100 jobs each for comprehensive validation")
        print("5. Note: Browsers will be visible for monitoring (headless=False)")
        
        # Run all tests
        await self.test_system_setup()
        await self.test_module_imports()
        await self.test_database_connection()
        await self.test_scraper_initialization()
        await self.test_pipeline_initialization()
        await self.test_naukri_scraper_functionality()
        await self.test_linkedin_scraper_functionality()
        
        # Print results summary
        self.print_header("Test Results Summary")
        
        print(f"Tests passed: {self.passed_count}/{self.test_count}")
        
        # Detailed results
        for test_name, result in self.results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"   {test_name.replace('_', ' ').title()}: {status}")
        
        if self.passed_count == self.test_count:
            self.print_status("🎉 All tests passed! Setup is complete and ready to use.", "✅")
            print("\n🚀 Next steps:")
            print("1. Start scraping: python src/main.py")
            print("2. Run comprehensive tests: python tests/run_tests.py all")
            print("3. Test individual components: python tests/run_tests.py naukri")
        else:
            self.print_status("⚠️ Some tests failed. Check the output above for details.", "❌")
            print("\n🔧 Troubleshooting:")
            print("1. Check if virtual environment is activated")
            print("2. Install dependencies: pip install -r requirements.txt")
            print("3. Check MongoDB connection if database tests failed")
            print("4. Review error messages above")
        
        return self.passed_count == self.test_count


async def main():
    """Main test runner."""
    test_suite = JobScraperTestSuite()
    success = await test_suite.run_all_tests()
    return success


if __name__ == "__main__":
    try:
        success = asyncio.run(main())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⏹️ Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n💥 Unexpected error: {e}")
        sys.exit(1)
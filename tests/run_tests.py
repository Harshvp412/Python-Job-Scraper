#!/usr/bin/env python3
"""Main test runner for the job scraping pipeline."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


async def run_naukri_tests():
    """Run Naukri scraper tests."""
    print("🧪 Running Naukri Scraper Tests")
    print("=" * 50)
    
    try:
        from tests.test_naukri_scraper import run_basic_tests
        await run_basic_tests()
        return True
    except Exception as e:
        print(f"❌ Naukri tests failed: {e}")
        return False


async def run_linkedin_tests():
    """Run LinkedIn scraper tests."""
    print("\n🧪 Running LinkedIn Scraper Tests")
    print("=" * 50)
    
    try:
        from tests.test_linkedin_scraper import run_basic_tests
        await run_basic_tests()
        return True
    except Exception as e:
        print(f"❌ LinkedIn tests failed: {e}")
        return False


async def run_pipeline_tests():
    """Run pipeline tests."""
    print("\n🧪 Running Pipeline Tests")
    print("=" * 50)
    
    try:
        from tests.test_pipeline import run_basic_tests
        await run_basic_tests()
        return True
    except Exception as e:
        print(f"❌ Pipeline tests failed: {e}")
        return False


async def run_all_tests():
    """Run all tests."""
    print("🚀 Running All Tests")
    print("=" * 70)
    
    results = []
    
    # Run Naukri tests
    results.append(await run_naukri_tests())
    
    # Run LinkedIn tests
    results.append(await run_linkedin_tests())
    
    # Run Pipeline tests
    results.append(await run_pipeline_tests())
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 Test Results Summary")
    print("=" * 70)
    
    test_names = ["Naukri Scraper", "LinkedIn Scraper", "Pipeline"]
    for i, result in enumerate(results):
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_names[i]}: {status}")
    
    passed = sum(results)
    total = len(results)
    print(f"\n🎯 Overall: {passed}/{total} test suites passed")
    
    if passed == total:
        print("🎉 All tests passed successfully!")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")


async def main():
    """Main test runner."""
    print("🧪 Job Scraping Pipeline Test Suite")
    print("=" * 70)
    
    if len(sys.argv) > 1:
        test_type = sys.argv[1].lower()
        
        if test_type == "naukri":
            await run_naukri_tests()
        elif test_type == "linkedin":
            await run_linkedin_tests()
        elif test_type == "pipeline":
            await run_pipeline_tests()
        elif test_type == "all":
            await run_all_tests()
        else:
            print(f"❌ Unknown test type: {test_type}")
            print("Available options: naukri, linkedin, pipeline, all")
            return
    else:
        # Interactive mode
        print("Available test options:")
        print("   1. Naukri Scraper")
        print("   2. LinkedIn Scraper")
        print("   3. Pipeline")
        print("   4. All Tests")
        print("   5. Exit")
        
        while True:
            try:
                choice = input("\nSelect test option (1-5): ").strip()
                
                if choice == "1":
                    await run_naukri_tests()
                elif choice == "2":
                    await run_linkedin_tests()
                elif choice == "3":
                    await run_pipeline_tests()
                elif choice == "4":
                    await run_all_tests()
                elif choice == "5":
                    print("👋 Goodbye!")
                    break
                else:
                    print("❌ Invalid choice. Please select 1-5.")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())

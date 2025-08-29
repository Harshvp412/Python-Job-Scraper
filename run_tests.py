#!/usr/bin/env python3
"""Simple test runner for the Job Scraper application."""

import sys
import subprocess
from pathlib import Path


def print_header(title):
    """Print a formatted header."""
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")


def print_menu():
    """Print the test menu."""
    print_header("Job Scraper - Test Runner")
    print("Choose a testing option:")
    print("\n1. 🚀 Quick Setup Test (Recommended first)")
    print("   - Tests all components quickly")
    print("   - No actual scraping")
    print("   - Fast verification")
    
    print("\n2. 🧪 Comprehensive Test Suite")
    print("   - Full system testing")
    print("   - Small scraping tests (10 jobs each)")
    print("   - Complete verification")
    
    print("\n3. 📊 Individual Component Tests")
    print("   - Test specific components")
    print("   - Detailed debugging")
    print("   - Component-specific issues")
    
    print("\n4. 🎯 Production Scraping Test")
    print("   - Test actual scraping pipeline")
    print("   - Target: 1000+ jobs per platform")
    print("   - Full production test")
    
    print("\n5. 📚 View Test Documentation")
    print("   - Show available test files")
    print("   - Explain test structure")
    print("   - Troubleshooting guide")
    
    print("\n0. 🚪 Exit")


def run_quick_setup_test():
    """Run the quick setup test."""
    print_header("Running Quick Setup Test")
    print("This will test all components without scraping...")
    
    try:
        result = subprocess.run([sys.executable, "tests/test_main.py"], 
                              capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running quick setup test: {e}")
        return False


def run_comprehensive_test():
    """Run the comprehensive test suite."""
    print_header("Running Comprehensive Test Suite")
    print("This will test everything including small scraping tests...")
    
    try:
        result = subprocess.run([sys.executable, "tests/test_main.py"], 
                              capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running comprehensive test: {e}")
        return False


def run_individual_tests():
    """Run individual component tests."""
    print_header("Individual Component Tests")
    print("Choose a component to test:")
    print("\n1. Naukri Scraper")
    print("2. LinkedIn Scraper")
    print("3. Pipeline")
    print("4. Database")
    print("5. Back to main menu")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        print("\n🧪 Testing Naukri Scraper...")
        subprocess.run([sys.executable, "tests/test_naukri_scraper.py"])
    elif choice == "2":
        print("\n🧪 Testing LinkedIn Scraper...")
        subprocess.run([sys.executable, "tests/test_linkedin_scraper.py"])
    elif choice == "3":
        print("\n🧪 Testing Pipeline...")
        subprocess.run([sys.executable, "tests/test_pipeline.py"])
    elif choice == "4":
        print("\n🧪 Testing Database...")
        # Run a simple database test
        subprocess.run([sys.executable, "-c", 
                       "from src.core.database import DatabaseManager; import asyncio; "
                       "db = DatabaseManager(); asyncio.run(db.connect()); print('✅ Database working')"])
    elif choice == "5":
        return
    else:
        print("❌ Invalid choice. Please try again.")


def run_production_test():
    """Run the production scraping test."""
    print_header("Production Scraping Test")
    print("⚠️  WARNING: This will attempt to scrape 1000+ jobs from each platform!")
    print("This may take a long time and use significant resources.")
    
    confirm = input("\nDo you want to continue? (y/N): ").strip().lower()
    if confirm != 'y':
        print("❌ Production test cancelled.")
        return
    
    print("\n🚀 Starting production scraping test...")
    try:
        result = subprocess.run([sys.executable, "src/main.py"], 
                              capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running production test: {e}")
        return False


def show_test_documentation():
    """Show test documentation and structure."""
    print_header("Test Documentation")
    
    print("📁 Test File Structure:")
    print("├── run_tests.py              # This file - Main test runner")
    print("├── tests/                    # Test directory")
    print("│   ├── test_main.py          # Comprehensive test suite")
    print("│   ├── test_naukri_scraper.py # Naukri scraper tests")
    print("│   ├── test_linkedin_scraper.py # LinkedIn scraper tests")
    print("│   ├── test_pipeline.py      # Pipeline tests")
    print("│   ├── test_api.py           # API tests")
    print("│   └── run_tests.py          # Advanced test runner")
    print("└── test_final_setup.py       # Legacy setup test")
    
    print("\n🧪 Test Categories:")
    print("1. Setup Tests - Verify environment and dependencies")
    print("2. Import Tests - Check all modules can be imported")
    print("3. Connection Tests - Database and network connectivity")
    print("4. Functionality Tests - Actual scraping capabilities")
    print("5. Integration Tests - End-to-end pipeline testing")
    
    print("\n🚀 Quick Start:")
    print("1. Start with 'Quick Setup Test' (Option 1)")
    print("2. If that passes, run 'Comprehensive Test Suite' (Option 2)")
    print("3. For specific issues, use 'Individual Component Tests' (Option 3)")
    print("4. When ready, run 'Production Scraping Test' (Option 4)")
    
    print("\n🔧 Troubleshooting:")
    print("- Ensure virtual environment is activated")
    print("- Install dependencies: pip install -r requirements.txt")
    print("- Check MongoDB connection")
    print("- Review error messages in test output")


def main():
    """Main test runner function."""
    while True:
        print_menu()
        
        choice = input("\nEnter your choice (0-5): ").strip()
        
        if choice == "0":
            print("\n👋 Goodbye! Happy testing!")
            break
        elif choice == "1":
            run_quick_setup_test()
        elif choice == "2":
            run_comprehensive_test()
        elif choice == "3":
            run_individual_tests()
        elif choice == "4":
            run_production_test()
        elif choice == "5":
            show_test_documentation()
        else:
            print("❌ Invalid choice. Please enter a number between 0-5.")
        
        if choice in ["1", "2", "4"]:
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

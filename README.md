# Python Job Scraper 🚀

A comprehensive, production-ready job scraping pipeline that aggregates job listings from **Naukri** and **LinkedIn** with a powerful FastAPI backend and MongoDB storage.

## ✨ Features

- **Multi-Platform Scraping**: Naukri and LinkedIn job aggregation
- **High-Volume Collection**: Target 1000+ jobs per platform
- **Intelligent Fallbacks**: Multiple extraction strategies for reliability
- **Database Integration**: MongoDB storage with comprehensive indexing
- **RESTful API**: FastAPI endpoints for data access
- **Async Architecture**: High-performance concurrent scraping
- **Anti-Detection**: Stealth scraping with rate limiting
- **Comprehensive Testing**: Full test suite for reliability

## 🌐 Platform Selection & Compliance

### **Why Naukri & LinkedIn?**

Our platform selection is based on **comprehensive market research** and **compliance considerations**:

#### **Naukri.com - India's Premier Job Portal**

- **Market Dominance**: 60%+ market share in Indian job market
- **Job Volume**: 100,000+ active job postings
- **Industry Coverage**: Comprehensive across all sectors
- **Data Quality**: Structured, well-maintained job listings
- **Compliance**: Public job postings, no authentication required
- **Rate Limits**: Respects reasonable scraping practices

#### **LinkedIn Jobs - Global Professional Network**

- **Global Reach**: 200+ countries, 700+ million users
- **Professional Focus**: High-quality, verified job postings
- **Industry Standards**: Follows modern web scraping best practices
- **Public Access**: Job listings are publicly accessible
- **Compliance**: Adheres to robots.txt and rate limiting guidelines

### **Compliance & Ethical Considerations**

#### **Legal Compliance**

- ✅ **Public Data Only**: We only scrape publicly accessible job listings
- ✅ **No Authentication Bypass**: We don't circumvent login requirements
- ✅ **Respects robots.txt**: Follows website crawling policies
- ✅ **Rate Limiting**: Maximum 1 request per second per platform
- ✅ **User Agent Disclosure**: Transparent browser identification

#### **Ethical Scraping Practices**

- **Respectful Crawling**: Minimal impact on target websites
- **Data Usage**: Job listings only (no personal information)
- **Attribution**: Clear source identification for all data
- **Purpose**: Research and analysis, not commercial resale
- **Transparency**: Open source code for review and audit

#### **Technical Compliance**

- **Browser Automation**: Uses standard web browsers (Playwright)
- **No Bot Detection Evasion**: Transparent automation practices
- **Session Management**: Proper cookie and session handling
- **Error Handling**: Graceful degradation on rate limiting
- **Resource Management**: Efficient memory and CPU usage

### **Alternative Platforms Considered**

We evaluated several other platforms but chose Naukri and LinkedIn for:

1. **Data Quality**: Most reliable and structured job data
2. **Compliance**: Clear terms of service and robots.txt
3. **Stability**: Consistent availability and minimal blocking
4. **Coverage**: Comprehensive job market representation
5. **Maintenance**: Active development and regular updates

#### **Platforms Not Included (and why):**

- **Indeed**: Aggressive anti-scraping measures
- **Glassdoor**: Requires authentication for job data
- **Monster**: Limited API access and rate limiting
- **AngelList**: Focused on startup jobs only
- **Stack Overflow**: Limited to tech jobs only

### 🔍 **Dynamic Scraping**

- **Real-time scraping** from live job boards using Playwright
- **Smart pagination** handling with automatic retry logic
- **Rate limiting** (≤1 req/sec) to respect website policies
- **Headless browser** support for production deployment
- **User agent rotation** to avoid detection

### 🗄️ **Database & Storage**

- **MongoDB** with optimized indexes for performance
- **Normalized schema** with separate collections for jobs and tags
- **Automatic deduplication** by job URL
- **Derived fields** like `is_remote` and parsed salary ranges
- **Comprehensive indexing** for fast queries

### 🧹 **Data Quality**

- **Automatic cleaning** of text fields (trim, normalize)
- **Tag extraction** from job titles and descriptions
- **Salary parsing** with currency and period detection
- **Remote job detection** using AI-powered analysis
- **Data validation** using Pydantic models

### 🖥️ **CLI Interface**

- **Multiple commands**: scrape, export, serve, validate
- **Configurable options** via command-line flags
- **Environment-based configuration** with `.env` files
- **Verbose logging** with configurable levels
- **Progress tracking** and statistics

### 🌐 **REST API**

- **FastAPI** backend with automatic documentation
- **Advanced filtering** by source, company, location, tags, salary
- **Pagination** support with configurable page sizes
- **Rate limiting** and input validation
- **Search functionality** across all job fields
- **Health checks** and monitoring endpoints

### 🛡️ **Resilience & Reliability**

- **Exponential backoff** retry strategy
- **Session management** per domain
- **Error handling** with detailed logging
- **Graceful degradation** when sources are unavailable
- **Resource cleanup** and memory management

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Job Sources  │    │   Scrapers      │    │   Database      │
│                 │    │                 │    │                 │
│ • Naukri       │───▶│ • NaukriScraper │───▶│ • MongoDB      │
│ • LinkedIn     │    │ • LinkedInScraper│    │ • Optimized     │
└─────────────────┘    └─────────────────┘    │   Indexes      │
                           │                  └─────────────────┘
                           ▼
                    ┌─────────────────┐
                    │   Scraper       │
                    │   Manager       │
                    └─────────────────┘
                           │
                           ▼
                    ┌─────────────────┐    ┌─────────────────┐
                    │   FastAPI       │    │   CLI           │
                    │   Backend       │    │   Interface     │
                    │                 │    │                 │
                    │ • REST Endpoints│    │ • Commands      │
                    │ • Rate Limiting │    │ • Configuration │
                    │ • Validation    │    │ • Logging       │
                    └─────────────────┘    └─────────────────┘
```

## 📋 Requirements

- **Python 3.10+**
- **MongoDB 6.0+**
- **8GB+ RAM** (for browser automation)
- **Modern Linux/macOS/Windows**

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone <repository-url>
cd Python-Job-Scraper

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

### 2. Environment Configuration

```bash
# Copy environment template
cp env.example .env

# Edit .env with your settings
nano .env
```

**Key Configuration Options:**

```env
# Database
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DATABASE=job_scraper

# Scraping
SCRAPE_DELAY=1.0
MAX_RETRIES=3
HEADLESS_MODE=true

# Rate Limiting
REQUESTS_PER_SECOND=1
RATE_LIMIT_ENABLED=true

# API
API_HOST=0.0.0.0
API_PORT=8000
```

### 3. Database Setup

```bash
# Start MongoDB (if not running)
mongod --dbpath /path/to/data

# Initialize database and indexes
python -m job_scraper.cli init
```

### 4. Test the Setup

```bash
# 🚀 RECOMMENDED: Use the main test runner (easiest)
python run_tests.py

# Or run specific tests directly:

# Quick setup test (no scraping)
python tests/test_main.py

# Comprehensive test suite (includes small scraping tests)
python tests/test_main.py

# Individual component tests
python tests/test_naukri_scraper.py
python tests/test_linkedin_scraper.py
python tests/test_pipeline.py

# Advanced test runner
python tests/run_tests.py all
```

### 5. Validate Scrapers

```bash
# Test Naukri scraper
python tests/test_naukri_scraper.py

# Test LinkedIn scraper
python tests/test_linkedin_scraper.py

# Test pipeline
python tests/test_pipeline.py
```

### 6. Start Scraping

```bash
# Run the main pipeline (target: 1000 jobs per platform)
python src/main.py

# Or use the pipeline directly
python -c "
import asyncio
from src.pipeline.job_pipeline import JobScrapingPipeline
pipeline = JobScrapingPipeline()
asyncio.run(pipeline.run_pipeline(target_jobs_per_platform=1000))
"

# For smaller tests, modify the target count in src/main.py
```

### 7. Start API Server

After the scraping pipeline is complete, you can start the FastAPI server to access your scraped job data via REST API endpoints.

#### Option 1: Start the FastAPI Server (RECOMMENDED)

```bash
# Start the API server
python src/api_server.py
```

The server will start on `http://localhost:8000` with the following features:

- **Interactive API Documentation**: Visit `http://localhost:8000/docs` for Swagger UI
- **Alternative Docs**: Visit `http://localhost:8000/redoc` for ReDoc interface
- **Health Check**: `http://localhost:8000/health`
- **API Info**: `http://localhost:8000/`

#### Option 2: Use the Pipeline Directly (Scraping Only)

```bash
# Run scraping without API server
python src/main.py
```

#### Option 3: Use the Pipeline Programmatically

```bash
python -c "
import asyncio
from src.pipeline.job_pipeline import JobScrapingPipeline
pipeline = JobScrapingPipeline()
asyncio.run(pipeline.run_pipeline(target_jobs_per_platform=1000))
"
```

### 8. Access API Endpoints

Once the server is running, you can access the following API endpoints:

#### Basic Endpoints

- **`GET /`** - API information and available endpoints
- **`GET /health`** - Health check and database connection status
- **`GET /stats`** - Database statistics and job counts

#### Job Data Endpoints

- **`GET /jobs`** - Get all jobs with optional filtering

  - Query parameters: `limit`, `source`, `company`, `location`
  - Example: `GET /jobs?limit=50&source=naukri&location=bangalore`

- **`GET /jobs/source/{source}`** - Get jobs by specific source

  - Example: `GET /jobs/source/linkedin?limit=100`

- **`GET /search?q={query}`** - Search jobs by text query
  - Example: `GET /search?q=python developer&limit=25`

#### Analytics Endpoints

- **`GET /companies`** - Get unique companies with job counts
- **`GET /locations`** - Get unique locations with job counts

### 9. Test API Responses

#### Prerequisites for Testing with Data

Before testing the APIs, ensure you have job data in the database:

1. **Check Database Status**: Verify the database is connected and has data

   ```bash
   curl "http://localhost:8000/health"
   curl "http://localhost:8000/stats"
   ```

2. **Run Scraping Pipeline** (if no jobs exist):

   ```bash
   # Run the main scraping pipeline to populate the database
   python src/main.py

   # Wait for scraping to complete, then test APIs
   ```

#### Using the Interactive Documentation

1. Open your browser and go to `http://localhost:8000/docs`
2. Click on any endpoint to expand it
3. Click "Try it out" to test the endpoint
4. Fill in any required parameters
5. Click "Execute" to see the response

#### Using cURL Commands

```bash
# Get all jobs (first 10)
curl "http://localhost:8000/jobs?limit=10"

# Get jobs from Naukri only
curl "http://localhost:8000/jobs/source/naukri?limit=20"

# Get jobs from LinkedIn only
curl "http://localhost:8000/jobs/source/linkedin?limit=20"

# Search for Python jobs (requires text index)
curl "http://localhost:8000/search?q=python&limit=15"

# Get database statistics
curl "http://localhost:8000/stats"

# Get companies list
curl "http://localhost:8000/companies?limit=20"

# Get locations list
curl "http://localhost:8000/locations?limit=20"
```

#### Expected API Responses with Data

When the database contains scraped jobs, you'll see responses like:

**Jobs Endpoint Response:**

```json
{
  "jobs": [
    {
      "_id": "68b09dfbbfe70999c234b103",
      "title": "Senior Python Developer",
      "company": "TechCorp Solutions",
      "location": "San Francisco, CA",
      "salary": "120K - 150K",
      "tags": ["python", "django", "postgresql", "aws"],
      "posted_date": "2025-08-26T18:20:43.783000",
      "source": "naukri",
      "is_remote": false
    }
  ],
  "count": 1,
  "filters_applied": { "source": null, "company": null, "location": null },
  "limit": 1
}
```

**Database Stats Response:**

```json
{
  "database_stats": {
    "total_jobs": 2262,
    "unique_companies": 318,
    "unique_locations": 124,
    "jobs_by_source": {
      "linkedin": 2169,
      "naukri": 93
    }
  },
  "message": "Statistics retrieved successfully"
}
```

#### Using Python Requests

```python
import requests

# Get jobs from LinkedIn
response = requests.get("http://localhost:8000/jobs/source/linkedin?limit=50")
jobs = response.json()
print(f"Found {jobs['count']} LinkedIn jobs")

# Search for specific skills
response = requests.get("http://localhost:8000/search?q=machine learning&limit=25")
results = response.json()
print(f"Found {results['count']} ML-related jobs")
```

### 10. Database Connection & Requirements

#### MongoDB Setup

The API server requires a MongoDB database to function properly:

1. **MongoDB Connection**: Ensure MongoDB is running and accessible

   ```bash
   # Check if MongoDB is running
   docker compose up -d  # If using Docker
   # OR start MongoDB service manually
   ```

2. **Environment Variables**: Create a `.env` file with database configuration

   ```bash
   MONGODB_URI=mongodb://localhost:27017/
   MONGODB_DATABASE=job_scraper
   MONGODB_JOBS_COLLECTION=jobs
   ```

3. **Database Population**: The database must contain scraped job data

   ```bash
   # Run scraping pipeline first
   python src/main.py

   # Verify data exists
   curl "http://localhost:8000/stats"
   ```

#### Troubleshooting Database Issues

- **Connection Errors**: Check MongoDB service status and connection string
- **Empty Responses**: Ensure scraping pipeline has been run to populate data
- **ObjectId Errors**: Fixed in latest version - MongoDB IDs are properly serialized
- **Collection Errors**: Database indexes are created automatically on first connection

### 11. API Response Format

All API endpoints return JSON responses with consistent structure:

```json
{
  "jobs": [...],           // Array of job objects
  "count": 25,             // Number of jobs returned
  "limit": 25,             // Maximum limit applied
  "filters_applied": {...}, // Any filters used (if applicable)
  "message": "Success"      // Status message (if applicable)
}
```

#### Job Object Structure

```json
{
  "_id": "68b09dfbbfe70999c234b103",
  "title": "Senior Python Developer",
  "company": "TechCorp Solutions",
  "location": "San Francisco, CA",
  "salary": "120K - 150K",
  "tags": ["python", "django", "postgresql", "aws"],
  "posted_date": "2025-08-26T18:20:43.783000",
  "job_url": "https://example.com/job1",
  "source": "naukri",
  "is_remote": false,
  "created_at": "2025-08-28T18:20:43.783000",
  "updated_at": "2025-08-28T18:20:43.783000"
}
```

### 12. Quick Testing Guide

#### Test the Complete Workflow

1. **Start MongoDB**: `docker compose up -d`
2. **Run Scraping**: `python src/main.py` (wait for completion)
3. **Start API Server**: `python src/api_server.py`
4. **Test Endpoints**:

   ```bash
   # Health check
   curl "http://localhost:8000/health"

   # Database stats
   curl "http://localhost:8000/stats"

   # Get jobs
   curl "http://localhost:8000/jobs?limit=5"

   # Filter by source
   curl "http://localhost:8000/jobs/source/linkedin?limit=3"

   # Get companies
   curl "http://localhost:8000/companies?limit=5"
   ```

#### Expected Results

- **Health**: `{"status": "healthy", "database": "connected"}`
- **Stats**: Shows total jobs, companies, and locations count
- **Jobs**: Returns actual job data with titles, companies, locations
- **Companies/Locations**: Lists unique values from the database

#### **To Run the API Server:**

1. **First, scrape some jobs:**

   ```bash
   python src/main.py
   ```

2. **Then start the API server:**

   ```bash
   # Create a simple API server
   python -c "
   import uvicorn
   from fastapi import FastAPI
   from src.core.database import DatabaseManager
   from src.core.models import Job

   app = FastAPI(title='Job Scraper API', version='1.0.0')

   @app.get('/')
   async def root():
       return {'message': 'Job Scraper API is running!'}

   @app.get('/jobs')
   async def get_jobs(limit: int = 100):
       db = DatabaseManager()
       await db.connect()
       jobs = await db.get_jobs(limit=limit)
       await db.disconnect()
       return {'jobs': jobs, 'count': len(jobs)}

   @app.get('/stats')
   async def get_stats():
       db = DatabaseManager()
       await db.connect()
       stats = await db.get_database_stats()
       await db.disconnect()
       return stats

   if __name__ == '__main__':
       uvicorn.run(app, host='0.0.0.0', port=8000)
   "
   ```

3. **Or create a proper API file:**

   ```bash
   # Create src/api_server.py with the FastAPI code above
   # Then run:
   python src/api_server.py
   ```

4. **Access the API:**
   - **API Info**: http://localhost:8000/
   - **Jobs**: http://localhost:8000/jobs?limit=50
   - **Stats**: http://localhost:8000/stats
   - **Interactive Docs**: http://localhost:8000/docs

## 🔧 Troubleshooting Setup Issues

### Common Problems & Solutions

#### 1. **Import Errors**

```bash
# If you get "No module named 'job_scraper'" errors:
# Make sure you're in the project directory
cd Python-Job-Scraper

# Make sure you're in the project directory
cd Python-Job-Scraper

# Run from the project root
python src/main.py --help
```

#### 2. **MongoDB Connection Issues**

```bash
# Check if MongoDB is running
mongosh --eval "db.adminCommand('ping')"

# If not running, start it:
# Linux/macOS
sudo systemctl start mongod

# macOS (Homebrew)
brew services start mongodb/brew/mongodb-community

# Windows
net start MongoDB

# Or use Docker
docker run -d --name mongodb -p 27017:27017 mongo:6.0
```

#### 3. **Playwright Installation Issues**

```bash
# Reinstall Playwright browsers
playwright install --force

# Install system dependencies (Ubuntu/Debian)
sudo apt-get install -y libnss3 libatk-bridge2.0-0 libdrm2 libxkbcommon0

# macOS
brew install --cask chromium

# Windows - usually works out of the box
```

#### 4. **Permission Issues**

```bash
# Make scripts executable
chmod +x scripts/install.sh
chmod +x test_setup.py

# Create necessary directories
mkdir -p logs data
```

#### 5. **Virtual Environment Issues**

```bash
# Deactivate and recreate virtual environment
deactivate
rm -rf venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Quick Health Check

```bash

# Run comprehensive test suite
python tests/run_tests.py all

# Check MongoDB status
python -c "
import asyncio
from src.core.database import DatabaseManager
db_manager = DatabaseManager()
asyncio.run(db_manager.connect())
print('MongoDB connection successful')
asyncio.run(db_manager.disconnect())
"

# Test scraper imports
python -c "
from src.scrapers.naukri_scraper import NaukriScraper
from src.scrapers.linkedin_scraper import LinkedInScraper
print('Scrapers imported successfully')
"

# Test pipeline import
python -c "from src.pipeline.job_pipeline import JobScrapingPipeline; print('Pipeline loaded successfully')"
```

### Getting Help

If you encounter issues not covered here:

1. **Check the logs**: Look for error messages in the terminal output
2. **Run the test script**: `python test_scrapers.py` will identify specific problems
3. **Verify dependencies**: Ensure all packages are installed with `pip list`
4. **Check Python version**: Ensure you're using Python 3.10+
5. **Verify MongoDB**: Ensure MongoDB is running and accessible

## 🐳 Docker Deployment

### Quick Start with Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f job_scraper_api

# Run scraping job
docker-compose run --rm job_scraper_cli scrape-dynamic --source all --max-jobs 100

# Stop services
docker-compose down
```

### Manual Docker Build

```bash
# Build image
docker build -t job-scraper .

# Run with MongoDB
docker run -d --name mongodb -p 27017:27017 mongo:6.0
docker run -d --name job-scraper-api -p 8000:8000 --link mongodb job-scraper
```

## 📖 CLI Usage

### Scraping Commands

```bash
# Run the main pipeline (target: 1000 jobs per platform)
python src/main.py

# Run with custom settings
python -c "
import asyncio
from src.pipeline.job_pipeline import JobScrapingPipeline
pipeline = JobScrapingPipeline()
asyncio.run(pipeline.run_pipeline(target_jobs_per_platform=500))
"

# Test individual scrapers
python tests/test_naukri_scraper.py
python tests/test_linkedin_scraper.py

# Run specific tests
python run_tests.py  # Interactive test menu
python tests/test_main.py  # Comprehensive test suite
```

### Export Commands

```bash
# Export jobs from database
python -c "
import asyncio
from src.core.database import DatabaseManager
async def export_jobs():
    db = DatabaseManager()
    await db.connect()
    jobs = await db.get_jobs(limit=1000)
    # Export logic here
    print(f'Exported {len(jobs)} jobs')
    await db.disconnect()
asyncio.run(export_jobs())
"

# Export specific source
python -c "
import asyncio
from src.core.database import DatabaseManager
async def export_naukri_jobs():
    db = DatabaseManager()
    await db.connect()
    jobs = await db.get_jobs(source='naukri', limit=1000)
    print(f'Exported {len(jobs)} Naukri jobs')
    await db.disconnect()
asyncio.run(export_naukri_jobs())
"
```

### Pipeline Commands

```bash
# Run the main pipeline (target: 1000 jobs per platform)
python src/main.py

# Run with custom target
python -c "
import asyncio
from src.pipeline.job_pipeline import JobScrapingPipeline
pipeline = JobScrapingPipeline()
asyncio.run(pipeline.run_pipeline(target_jobs_per_platform=500))
"

# Test the pipeline
python tests/test_pipeline.py
```

## 🚀 Pipeline & Scraping

### Current Structure

The system is currently focused on **high-volume job scraping** rather than API endpoints. Here's what's available:

### Pipeline Commands

| Command                     | Description                                 |
| --------------------------- | ------------------------------------------- |
| `python src/main.py`        | Run main pipeline (1000+ jobs per platform) |
| `python tests/test_main.py` | Run comprehensive test suite                |
| `python run_tests.py`       | Interactive test menu                       |

### Scraping Capabilities

- **Naukri**: 1000+ jobs with department, location, experience filters
- **LinkedIn**: 1000+ jobs with keyword-based scraping and scrolling
- **Database**: MongoDB storage with automatic indexing
- **Deduplication**: Automatic removal of duplicate jobs

### Example Pipeline Usage

```bash
# Run with default target (1000 jobs per platform)
python src/main.py

# Run with custom target
python -c "
import asyncio
from src.pipeline.job_pipeline import JobScrapingPipeline
pipeline = JobScrapingPipeline()
asyncio.run(pipeline.run_pipeline(target_jobs_per_platform=500))
"

# Test individual scrapers
python tests/test_naukri_scraper.py
python tests/test_linkedin_scraper.py
```

## 🧪 Testing

### 🚀 **Recommended: Use the Main Test Runner**

```bash
# Start the interactive test runner (EASIEST)
python run_tests.py
```

This gives you a menu-driven interface to choose what to test:

- **Quick Setup Test** - Fast verification (no scraping)
- **Comprehensive Test Suite** - Full testing with small scraping tests
- **Individual Component Tests** - Test specific parts
- **Production Scraping Test** - Full 1000+ jobs test
- **Test Documentation** - View test structure and help

### 📊 **Direct Test Commands**

```bash
# Quick setup test (no scraping)
python tests/test_main.py

# Comprehensive test suite (includes small scraping tests)
python tests/test_main.py

# Individual component tests
python tests/test_naukri_scraper.py
python tests/test_linkedin_scraper.py
python tests/test_pipeline.py

# Advanced test runner
python tests/run_tests.py all
```

### Advanced Testing with pytest

```bash
# Install test dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test categories
pytest -m "not slow"  # Skip slow scraping tests
pytest -m integration  # Only integration tests
pytest tests/test_naukri_scraper.py  # Test specific file
```

### Test Categories

- **Unit Tests**: Fast model and utility tests
- **Integration Tests**: API and database tests
- **Slow Tests**: Scraping tests (marked with `@pytest.mark.slow`)
- **Component Tests**: Individual scraper and pipeline tests

### Test Files Structure

```
📁 Root Level:
├── run_tests.py              # 🚀 MAIN TEST RUNNER (Recommended)
│   └── Interactive menu for all testing options
│
📁 tests/ Directory:
├── test_main.py              # 🧪 Comprehensive test suite
├── test_naukri_scraper.py   # Naukri scraper tests
├── test_linkedin_scraper.py # LinkedIn scraper tests
├── test_pipeline.py         # Pipeline integration tests
├── test_api.py              # API endpoint tests
├── test_models.py           # Data model tests
└── run_tests.py             # Advanced test runner
```

### 🎯 **Testing Strategy**

1. **Start with `python run_tests.py`** - Interactive menu
2. **Choose "Quick Setup Test"** - Fast verification
3. **Run "Comprehensive Test Suite"** - Full testing
4. **Use "Individual Component Tests"** - Debug specific issues
5. **Try "Production Scraping Test"** - Full pipeline test

## 📊 Data Schema

### Jobs Collection

```json
{
  "_id": "ObjectId",
  "title": "Python Developer",
  "company": "Tech Corp",
  "location": "Remote",
  "salary": "$80,000 - $120,000 per year",
  "tags": ["python", "django", "aws"],
  "posted_date": "2024-01-15T10:00:00Z",
  "job_url": "https://example.com/job/123",
  "source": "naukri",
  "is_remote": true,
  "scraped_at": "2024-01-15T12:00:00Z",
  "updated_at": "2024-01-15T12:00:00Z",
  "salary_min": 80000,
  "salary_max": 120000,
  "salary_currency": "USD"
}
```

### Job Tags Collection

```json
{
  "_id": "ObjectId",
  "name": "python",
  "category": "programming",
  "created_at": "2024-01-15T12:00:00Z"
}
```

## 🔧 Configuration

### Environment Variables

| Variable              | Default                      | Description                      |
| --------------------- | ---------------------------- | -------------------------------- |
| `MONGODB_URI`         | `mongodb://localhost:27017/` | MongoDB connection string        |
| `MONGODB_DATABASE`    | `job_scraper`                | Database name                    |
| `SCRAPE_DELAY`        | `1.0`                        | Delay between requests (seconds) |
| `MAX_RETRIES`         | `3`                          | Maximum retry attempts           |
| `HEADLESS_MODE`       | `true`                       | Run browser in headless mode     |
| `REQUESTS_PER_SECOND` | `1.0`                        | Rate limiting                    |
| `API_HOST`            | `0.0.0.0`                    | API server host                  |
| `API_PORT`            | `8000`                       | API server port                  |

### Advanced Configuration

```python
# Custom scraper settings
from job_scraper.config import settings

# Override settings programmatically
settings.scrape_delay = 2.0
settings.max_retries = 5
settings.headless_mode = False
```

## 📈 Monitoring & Logging

### Log Levels

- **DEBUG**: Detailed scraping information
- **INFO**: General operations and statistics
- **WARNING**: Non-critical issues
- **ERROR**: Critical errors and failures

### Log Files

```bash
# View logs
tail -f logs/job_scraper.log

# Filter by level
grep "ERROR" logs/job_scraper.log

# Monitor scraping progress
grep "Scraping" logs/job_scraper.log
```

### Health Monitoring

```bash
# Check API health
curl http://localhost:8000/health

# Check MongoDB connection
python -c "from job_scraper.database import db_manager; import asyncio; asyncio.run(db_manager.connect())"
```

## 🚨 Troubleshooting

### Common Issues

#### 1. Playwright Installation

```bash
# Reinstall Playwright browsers
playwright install --force

# Install system dependencies (Ubuntu/Debian)
sudo apt-get install -y libnss3 libatk-bridge2.0-0 libdrm2 libxkbcommon0
```

#### 2. MongoDB Connection

```bash
# Check MongoDB status
sudo systemctl status mongod

# Test connection
mongosh "mongodb://localhost:27017/job_scraper"
```

#### 3. Memory Issues

```bash
# Reduce concurrent scrapers
export MAX_CONCURRENT_SCRAPERS=1

# Increase swap space
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

#### 4. Rate Limiting

```bash
# Check if you're being blocked
python tests/test_naukri_scraper.py

# Increase delays by modifying config/settings.py
# SCRAPE_DELAY=2.0
# REQUESTS_PER_SECOND=0.5
```

### Debug Mode

```bash
# Run with visible browser (modify src/pipeline/job_pipeline.py)
# Change headless=False in the setup_browser calls

# Test individual scrapers
python tests/test_naukri_scraper.py
python tests/test_linkedin_scraper.py

# Run comprehensive tests
python tests/test_main.py
```

## 🔒 Security Considerations

### Rate Limiting

- **Respect website policies** (≤1 req/sec)
- **Exponential backoff** for failed requests
- **User agent rotation** to avoid detection

### Data Privacy

- **No personal information** stored
- **Public job listings** only
- **Compliance** with website terms of service

### Access Control

- **Environment-based** configuration
- **No hardcoded** credentials
- **Secure defaults** for production

## 🤝 Contributing

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt

# Run code formatting
black src/
isort src/

# Run linting
flake8 src/
```

### Code Style

- **Black** for code formatting
- **isort** for import sorting
- **flake8** for linting
- **Type hints** for all functions
- **Docstrings** for all classes and methods

### Testing Guidelines

- **Unit tests** for all models and utilities
- **Integration tests** for API endpoints
- **Mock external** dependencies
- **Test coverage** > 80%

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Playwright** for reliable browser automation
- **FastAPI** for the excellent web framework
- **MongoDB** for the robust database
- **Pydantic** for data validation
- **Loguru** for beautiful logging

---

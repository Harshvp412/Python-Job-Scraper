# ⚙️ Configuration Guide

## Overview

The Job Scraper application uses a comprehensive configuration system that supports multiple environments, environment variables, and configuration files. This guide covers all configuration options and how to customize them for your needs.

## 🏗️ Configuration Architecture

The configuration system is organized into three main layers:

```
┌─────────────────────────────────────────────────────────┐
│                Environment Variables                     │
│              (Highest Priority)                        │
├─────────────────────────────────────────────────────────┤
│                Configuration Files                      │
│              (Medium Priority)                         │
├─────────────────────────────────────────────────────────┤
│                Default Values                          │
│              (Lowest Priority)                         │
└─────────────────────────────────────────────────────────┘
```

### Configuration Priority Order

1. **Environment Variables** (highest priority)
2. **Configuration Files** (medium priority)
3. **Default Values** (lowest priority)

---

## 🌍 Environment Configuration

### Environment Variables

The application automatically detects the environment and applies appropriate settings:

```bash
# Set environment
export ENVIRONMENT=production  # Options: development, testing, staging, production
```

### Environment-Specific Behavior

| Environment     | Debug Mode  | Log Level | Headless    | Max Jobs | Rate Limiting |
| --------------- | ----------- | --------- | ----------- | -------- | ------------- |
| **Development** | ✅ Enabled  | DEBUG     | ❌ Disabled | 100      | Relaxed       |
| **Testing**     | ❌ Disabled | INFO      | ✅ Enabled  | 50       | Standard      |
| **Staging**     | ❌ Disabled | INFO      | ✅ Enabled  | 500      | Standard      |
| **Production**  | ❌ Disabled | WARNING   | ✅ Enabled  | 1000     | Strict        |

---

## 🔧 Core Configuration

### 1. Database Configuration

#### Environment Variables

```bash
# MongoDB Connection
export MONGODB_URI="mongodb://localhost:27017/"
export DATABASE_NAME="job_scraper"
export DATABASE_MAX_CONNECTIONS="100"
export DATABASE_TIMEOUT_MS="5000"
```

#### Configuration File

```python
# config/settings.py
mongodb_uri: str = "mongodb://localhost:27017/"
database_name: str = "job_scraper"
database_max_connections: int = 100
database_timeout_ms: int = 5000
```

#### Connection Options

```python
connection_options = {
    "maxPoolSize": 100,
    "serverSelectionTimeoutMS": 5000,
    "connectTimeoutMS": 5000,
    "socketTimeoutMS": 5000,
    "retryWrites": True,
    "w": "majority"
}
```

### 2. Scraping Configuration

#### Environment Variables

```bash
# Scraping Behavior
export HEADLESS_MODE="true"
export SCRAPE_DELAY="1.0"
export MAX_RETRIES="3"
export MAX_CONCURRENT_SCRAPERS="2"
export MAX_JOBS_PER_PLATFORM="1000"
export MAX_PAGES_PER_SEARCH="20"
export MAX_SCROLLS_PER_SEARCH="50"
```

#### Configuration File

```python
# config/settings.py
headless_mode: bool = True
scrape_delay: float = 1.0
max_retries: int = 3
max_concurrent_scrapers: int = 2
max_jobs_per_platform: int = 1000
max_pages_per_search: int = 20
max_scrolls_per_search: int = 50
```

### 3. Rate Limiting Configuration

#### Environment Variables

```bash
# Rate Limiting
export REQUESTS_PER_SECOND="1.0"
export RATE_LIMIT_ENABLED="true"
export PAGE_DELAY_MIN="2.0"
export PAGE_DELAY_MAX="3.0"
export SCROLL_DELAY_MIN="1.0"
export SCROLL_DELAY_MAX="2.0"
```

#### Configuration File

```python
# config/settings.py
requests_per_second: float = 1.0
rate_limit_enabled: bool = True
page_delay_min: float = 2.0
page_delay_max: float = 3.0
scroll_delay_min: float = 1.0
scroll_delay_max: float = 2.0
```

### 4. Browser Configuration

#### Environment Variables

```bash
# Browser Settings
export BROWSER_TIMEOUT="30000"
export BROWSER_VIEWPORT_WIDTH="1920"
export BROWSER_VIEWPORT_HEIGHT="1080"
export BROWSER_USER_AGENT="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
```

#### Configuration File

```python
# config/settings.py
browser_timeout: int = 30000
browser_viewport_width: int = 1920
browser_viewport_height: int = 1080
browser_user_agent: str = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
```

### 5. API Configuration

#### Environment Variables

```bash
# API Settings
export API_HOST="0.0.0.0"
export API_PORT="8000"
export API_DEBUG="false"
export API_RELOAD="false"
export API_WORKERS="4"
```

#### Configuration File

```python
# config/settings.py
api_host: str = "0.0.0.0"
api_port: int = 8000
api_debug: bool = False
api_reload: bool = False
api_workers: int = 4
```

---

## 🎯 Platform-Specific Configuration

### 1. Naukri Scraper Configuration

#### Departments

```python
# config/settings.py
naukri_departments: List[str] = [
    "IT", "Sales", "Marketing", "Finance", "HR", "Operations",
    "Engineering", "Design", "Product", "Data", "Analytics",
    "Customer Support", "Legal", "Administration"
]
```

#### Locations

```python
naukri_locations: List[str] = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
    "Pune", "Gurgaon", "Noida", "Kolkata", "Ahmedabad",
    "Remote", "Work from Home"
]
```

#### Experience Levels

```python
naukri_experience_levels: List[str] = [
    "Fresher", "1-3 years", "3-5 years", "5-8 years",
    "8-12 years", "12+ years"
]
```

#### Company Types

```python
naukri_company_types: List[str] = [
    "Startup", "MNC", "Product", "Service", "Consulting",
    "E-commerce", "Fintech", "Edtech", "Healthtech"
]
```

#### CSS Selectors

```python
# config/settings.py
naukri_selectors = {
    "job_container": ".srp-jobtuple-wrapper",
    "title": ".jobTuple__title",
    "company": ".jobTuple__company",
    "location": ".jobTuple__location",
    "experience": ".jobTuple__experience",
    "salary": ".jobTuple__salary",
    "skills": ".jobTuple__skills",
    "posted_date": ".jobTuple__postedDate"
}
```

#### Fallback Selectors

```python
naukri_fallback_selectors = [
    "div[class*='job']", "div[class*='listing']", "div[class*='result']",
    "div[class*='item']", "div[class*='card']", "div[class*='box']"
]
```

### 2. LinkedIn Scraper Configuration

#### Search Terms

```python
# config/settings.py
linkedin_search_terms: List[str] = [
    "python developer", "java developer", "javascript developer",
    "react developer", "full stack developer", "frontend developer",
    "backend developer", "devops engineer", "data engineer",
    "machine learning engineer", "ai engineer", "cloud engineer"
]
```

#### Locations

```python
linkedin_locations: List[str] = [
    "India", "United States", "United Kingdom", "Canada",
    "Australia", "Germany", "Netherlands", "Singapore"
]
```

#### Experience Levels

```python
linkedin_experience_levels: List[str] = [
    "Entry level", "Associate", "Mid-Senior level", "Senior level",
    "Executive", "Director", "VP"
]
```

#### CSS Selectors

```python
linkedin_selectors = {
    "job_container": ".job-search-card",
    "title": ".job-search-card__title",
    "company": ".job-search-card__subtitle",
    "location": ".job-search-card__location",
    "posted_time": ".job-search-card__listdate",
    "job_type": ".job-search-card__job-type"
}
```

---

## 📁 Configuration Files

### 1. Main Settings File

**File**: `config/settings.py`

```python
#!/usr/bin/env python3
"""Configuration settings for the Job Scraper application."""

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # Database Configuration
    mongodb_uri: str = "mongodb://localhost:27017/"
    database_name: str = "job_scraper"

    # Scraping Configuration
    headless_mode: bool = True
    scrape_delay: float = 1.0
    max_retries: int = 3

    class Config:
        env_file = ".env"
        case_sensitive = False
        env_prefix = "JOB_SCRAPER_"

# Global settings instance
settings = Settings()
```

### 2. Environment Configuration

**File**: `config/environment.py`

```python
#!/usr/bin/env python3
"""Environment-specific configuration."""

class EnvironmentConfig:
    """Environment configuration manager."""

    def __init__(self):
        self.environment = os.getenv("ENVIRONMENT", "development").lower()

    def get_environment_config(self):
        """Get environment-specific configuration."""
        if self.environment == "production":
            return self._get_production_config()
        else:
            return self._get_development_config()
```

### 3. Database Configuration

**File**: `config/database.py`

```python
#!/usr/bin/env python3
"""Database configuration and initialization."""

class DatabaseConfig:
    """Database configuration manager."""

    def __init__(self):
        self.mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        self.database_name = os.getenv("DATABASE_NAME", "job_scraper")
```

---

## 🔐 Environment File (.env)

Create a `.env` file in your project root:

```bash
# .env
# Environment
ENVIRONMENT=development

# Database
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=job_scraper
DATABASE_MAX_CONNECTIONS=100
DATABASE_TIMEOUT_MS=5000

# Scraping
HEADLESS_MODE=true
SCRAPE_DELAY=1.0
MAX_RETRIES=3
MAX_CONCURRENT_SCRAPERS=2
MAX_JOBS_PER_PLATFORM=1000

# Rate Limiting
REQUESTS_PER_SECOND=1.0
RATE_LIMIT_ENABLED=true
PAGE_DELAY_MIN=2.0
PAGE_DELAY_MAX=3.0

# Browser
BROWSER_TIMEOUT=30000
BROWSER_VIEWPORT_WIDTH=1920
BROWSER_VIEWPORT_HEIGHT=1080

# API
API_HOST=0.0.0.0
API_PORT=8000
API_DEBUG=false
API_WORKERS=4

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/job_scraper.log

# Security
ENABLE_RATE_LIMITING=true
ENABLE_USER_AGENT_ROTATION=true
ENABLE_PROXY_SUPPORT=false
```

---

## 🚀 Configuration Usage

### 1. In Python Code

```python
# Import configuration
from config.settings import settings
from config.environment import env_config

# Use settings
mongodb_uri = settings.mongodb_uri
headless_mode = settings.headless_mode

# Use environment config
env_settings = env_config.get_environment_config()
debug_mode = env_settings["debug"]
```

### 2. Dynamic Configuration

```python
# Override settings programmatically
from config.settings import settings

# Override for testing
settings.headless_mode = False
settings.scrape_delay = 2.0
settings.max_jobs_per_platform = 100
```

### 3. Environment-Specific Overrides

```python
# Check environment
if env_config.is_production():
    # Use production settings
    settings.headless_mode = True
    settings.scrape_delay = 1.0
elif env_config.is_development():
    # Use development settings
    settings.headless_mode = False
    settings.scrape_delay = 2.0
```

---

## 🔧 Advanced Configuration

### 1. Custom Scraper Configuration

```python
# config/scraper_config.py
SCRAPER_CONFIGS = {
    "naukri": {
        "base_url": "https://www.naukri.com",
        "search_patterns": [
            "https://www.naukri.com/{department}-jobs",
            "https://www.naukri.com/jobs-in-{location}"
        ],
        "selectors": {
            "job_container": ".srp-jobtuple-wrapper",
            "title": ".jobTuple__title"
        },
        "rate_limits": {
            "requests_per_second": 1.0,
            "page_delay": (2, 3)
        }
    }
}
```

### 2. Database Index Configuration

```python
# config/database.py
INDEX_CONFIGS = {
    "jobs": [
        {"fields": [("source", 1), ("scraped_at", -1)]},
        {"fields": [("company", 1), ("scraped_at", -1)]},
        {"fields": [("location", 1), ("scraped_at", -1)]},
        {"fields": [("tags", 1), ("scraped_at", -1)]},
        {"fields": [("title", "text"), ("description", "text")]},
        {"fields": [("job_url", 1)], "unique": True}
    ]
}
```

### 3. Logging Configuration

```python
# config/logging.py
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        }
    },
    "handlers": {
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": "logs/job_scraper.log",
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5,
            "formatter": "standard"
        }
    },
    "loggers": {
        "": {
            "handlers": ["file"],
            "level": "INFO",
            "propagate": True
        }
    }
}
```

---

## 🧪 Testing Configuration

### 1. Test Environment

```bash
# Set test environment
export ENVIRONMENT=testing
export MONGODB_URI="mongodb://localhost:27017/"
export DATABASE_NAME="job_scraper_test"
export HEADLESS_MODE="true"
export MAX_JOBS_PER_PLATFORM="50"
export SCRAPE_DELAY="1.0"
```

### 2. Test Configuration File

```python
# tests/conftest.py
import pytest
from config.settings import settings

@pytest.fixture(autouse=True)
def setup_test_config():
    """Setup test configuration."""
    # Override settings for testing
    settings.headless_mode = True
    settings.scrape_delay = 1.0
    settings.max_jobs_per_platform = 50
    settings.max_retries = 1
    yield
```

---

## 🚨 Troubleshooting Configuration

### 1. Common Issues

#### Environment Variables Not Loading

```bash
# Check if environment variables are set
echo $MONGODB_URI
echo $ENVIRONMENT

# Reload environment
source .env
```

#### Configuration File Not Found

```python
# Check file path
import os
print(os.path.exists("config/settings.py"))
print(os.getcwd())

# Use absolute path
from pathlib import Path
config_path = Path(__file__).parent / "config"
```

#### Settings Not Applied

```python
# Check if settings are loaded
from config.settings import settings
print(settings.dict())

# Force reload
import importlib
import config.settings
importlib.reload(config.settings)
```

### 2. Debug Configuration

```python
# Enable debug mode
import logging
logging.basicConfig(level=logging.DEBUG)

# Print all settings
from config.settings import settings
print("All settings:")
for key, value in settings.dict().items():
    print(f"  {key}: {value}")
```

### 3. Configuration Validation

```python
# Validate configuration
from config.environment import EnvironmentValidator

try:
    EnvironmentValidator.validate_environment()
    print("Configuration is valid")
except EnvironmentError as e:
    print(f"Configuration error: {e}")
```

---

## 📚 Configuration Best Practices

### 1. Security

- **Never commit sensitive data** to version control
- **Use environment variables** for secrets
- **Validate configuration** at startup
- **Use secure defaults** for production

### 2. Organization

- **Group related settings** logically
- **Use descriptive names** for configuration keys
- **Document all options** with examples
- **Provide sensible defaults** for all settings

### 3. Flexibility

- **Support multiple environments** (dev, test, staging, prod)
- **Allow runtime overrides** when needed
- **Use configuration inheritance** for common settings
- **Support configuration hot-reloading** in development

### 4. Validation

- **Validate configuration** at startup
- **Check required fields** are present
- **Validate data types** and ranges
- **Provide helpful error messages** for invalid config

---

## 🔗 Related Documentation

- [Installation Guide](../README.md#installation)
- [Architecture Overview](../ARCHITECTURE.md)
- [API Reference](../docs/API_REFERENCE.md)
- [Troubleshooting](../docs/TROUBLESHOOTING.md)

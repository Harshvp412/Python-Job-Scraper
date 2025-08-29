#!/usr/bin/env python3
"""Configuration settings for the Job Scraper application."""

import os
from typing import List, Dict, Any
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # ============================================================================
    # Database Configuration
    # ============================================================================
    mongodb_uri: str = "mongodb://localhost:27017/"
    database_name: str = "job_scraper"
    database_max_connections: int = 100
    database_timeout_ms: int = 5000
    
    # ============================================================================
    # Scraping Configuration
    # ============================================================================
    headless_mode: bool = True
    scrape_delay: float = 1.0
    max_retries: int = 3
    max_concurrent_scrapers: int = 2
    max_jobs_per_platform: int = 1000
    max_pages_per_search: int = 20
    max_scrolls_per_search: int = 50
    
    # ============================================================================
    # Rate Limiting Configuration
    # ============================================================================
    requests_per_second: float = 1.0
    rate_limit_enabled: bool = True
    page_delay_min: float = 2.0
    page_delay_max: float = 3.0
    scroll_delay_min: float = 1.0
    scroll_delay_max: float = 2.0
    
    # ============================================================================
    # Browser Configuration
    # ============================================================================
    browser_timeout: int = 30000
    browser_viewport_width: int = 1920
    browser_viewport_height: int = 1080
    browser_user_agent: str = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    
    # ============================================================================
    # API Configuration
    # ============================================================================
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_debug: bool = False
    api_reload: bool = False
    api_workers: int = 1
    
    # ============================================================================
    # Logging Configuration
    # ============================================================================
    log_level: str = "INFO"
    log_format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    log_file: str = "logs/job_scraper.log"
    log_max_size: int = 10 * 1024 * 1024  # 10MB
    log_backup_count: int = 5
    
    # ============================================================================
    # Naukri Scraper Configuration
    # ============================================================================
    naukri_departments: List[str] = [
        "IT", "Sales", "Marketing", "Finance", "HR", "Operations",
        "Engineering", "Design", "Product", "Data", "Analytics",
        "Customer Support", "Legal", "Administration"
    ]
    
    naukri_locations: List[str] = [
        "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
        "Pune", "Gurgaon", "Noida", "Kolkata", "Ahmedabad",
        "Remote", "Work from Home"
    ]
    
    naukri_experience_levels: List[str] = [
        "Fresher", "1-3 years", "3-5 years", "5-8 years",
        "8-12 years", "12+ years"
    ]
    
    naukri_company_types: List[str] = [
        "Startup", "MNC", "Product", "Service", "Consulting",
        "E-commerce", "Fintech", "Edtech", "Healthtech"
    ]
    
    # ============================================================================
    # LinkedIn Scraper Configuration
    # ============================================================================
    linkedin_search_terms: List[str] = [
        "python developer", "java developer", "javascript developer",
        "react developer", "full stack developer", "frontend developer",
        "backend developer", "devops engineer", "data engineer",
        "machine learning engineer", "ai engineer", "cloud engineer",
        "cybersecurity engineer", "software engineer"
    ]
    
    linkedin_locations: List[str] = [
        "India", "United States", "United Kingdom", "Canada",
        "Australia", "Germany", "Netherlands", "Singapore"
    ]
    
    linkedin_experience_levels: List[str] = [
        "Entry level", "Associate", "Mid-Senior level", "Senior level",
        "Executive", "Director", "VP"
    ]
    
    # ============================================================================
    # Data Processing Configuration
    # ============================================================================
    enable_data_cleaning: bool = True
    enable_tag_extraction: bool = True
    enable_salary_parsing: bool = True
    enable_remote_detection: bool = True
    max_title_length: int = 200
    max_company_length: int = 100
    max_location_length: int = 100
    max_skills_count: int = 10
    
    # ============================================================================
    # Performance Configuration
    # ============================================================================
    enable_caching: bool = True
    cache_ttl_seconds: int = 3600
    max_memory_usage_mb: int = 2048
    job_buffer_size: int = 100
    enable_compression: bool = True
    
    # ============================================================================
    # Security Configuration
    # ============================================================================
    enable_rate_limiting: bool = True
    enable_user_agent_rotation: bool = True
    enable_proxy_support: bool = False
    proxy_list: List[str] = []
    enable_ssl_verification: bool = True
    
    # ============================================================================
    # Monitoring Configuration
    # ============================================================================
    enable_metrics: bool = True
    enable_health_checks: bool = True
    health_check_interval: int = 30
    enable_performance_monitoring: bool = True
    enable_error_tracking: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        env_prefix = "JOB_SCRAPER_"


# Global settings instance
settings = Settings()


def get_scraper_config(platform: str) -> Dict[str, Any]:
    """Get platform-specific scraper configuration."""
    
    if platform.lower() == "naukri":
        return {
            "base_url": "https://www.naukri.com",
            "search_patterns": [
                "https://www.naukri.com/{department}-jobs",
                "https://www.naukri.com/jobs-in-{location}",
                "https://www.naukri.com/{experience}-jobs",
                "https://www.naukri.com/{company_type}-jobs"
            ],
            "selectors": {
                "job_container": ".srp-jobtuple-wrapper",
                "title": ".jobTuple__title",
                "company": ".jobTuple__company",
                "location": ".jobTuple__location",
                "experience": ".jobTuple__experience",
                "salary": ".jobTuple__salary",
                "skills": ".jobTuple__skills",
                "posted_date": ".jobTuple__postedDate"
            },
            "fallback_selectors": [
                "div[class*='job']", "div[class*='listing']", "div[class*='result']",
                "div[class*='item']", "div[class*='card']", "div[class*='box']"
            ],
            "rate_limits": {
                "requests_per_second": settings.requests_per_second,
                "page_delay": (settings.page_delay_min, settings.page_delay_max),
                "max_pages_per_search": settings.max_pages_per_search
            },
            "departments": settings.naukri_departments,
            "locations": settings.naukri_locations,
            "experience_levels": settings.naukri_experience_levels,
            "company_types": settings.naukri_company_types
        }
    
    elif platform.lower() == "linkedin":
        return {
            "base_url": "https://www.linkedin.com/jobs",
            "search_patterns": [
                "https://www.linkedin.com/jobs/search/?keywords={keyword}",
                "https://www.linkedin.com/jobs/search/?location={location}",
                "https://www.linkedin.com/jobs/search/?f_E={experience}"
            ],
            "selectors": {
                "job_container": ".job-search-card",
                "title": ".job-search-card__title",
                "company": ".job-search-card__subtitle",
                "location": ".job-search-card__location",
                "posted_time": ".job-search-card__listdate",
                "job_type": ".job-search-card__job-type"
            },
            "rate_limits": {
                "requests_per_second": settings.requests_per_second,
                "scroll_delay": (settings.scroll_delay_min, settings.scroll_delay_max),
                "max_scrolls_per_search": settings.max_scrolls_per_search
            },
            "search_terms": settings.linkedin_search_terms,
            "locations": settings.linkedin_locations,
            "experience_levels": settings.linkedin_experience_levels
        }
    
    else:
        raise ValueError(f"Unknown platform: {platform}")


def get_database_config() -> Dict[str, Any]:
    """Get database configuration."""
    return {
        "uri": settings.mongodb_uri,
        "database": settings.database_name,
        "max_connections": settings.database_max_connections,
        "timeout_ms": settings.database_timeout_ms
    }


def get_api_config() -> Dict[str, Any]:
    """Get API configuration."""
    return {
        "host": settings.api_host,
        "port": settings.api_port,
        "debug": settings.api_debug,
        "reload": settings.api_reload,
        "workers": settings.api_workers
    }


def get_logging_config() -> Dict[str, Any]:
    """Get logging configuration."""
    return {
        "level": settings.log_level,
        "format": settings.log_format,
        "file": settings.log_file,
        "max_size": settings.log_max_size,
        "backup_count": settings.log_backup_count
    }


# Export settings for easy access
__all__ = [
    "settings",
    "get_scraper_config",
    "get_database_config",
    "get_api_config",
    "get_logging_config"
]

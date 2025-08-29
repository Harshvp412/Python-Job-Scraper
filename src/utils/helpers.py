#!/usr/bin/env python3
"""Utility helper functions for the job scraping system."""

import re
import hashlib
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse, parse_qs


def clean_text(text: str, max_length: int = 200) -> str:
    """Clean and truncate text to fit database constraints."""
    if not text:
        return ""
    
    # Remove extra whitespace and newlines
    cleaned = re.sub(r'\s+', ' ', text.strip())
    
    # Truncate to max length
    return cleaned[:max_length] if len(cleaned) > max_length else cleaned


def extract_domain(url: str) -> str:
    """Extract domain from URL."""
    try:
        parsed = urlparse(url)
        return parsed.netloc.lower()
    except Exception:
        return "unknown"


def generate_job_hash(job_data: Dict[str, Any]) -> str:
    """Generate a unique hash for a job based on key fields."""
    key_fields = [
        job_data.get('title', ''),
        job_data.get('company', ''),
        job_data.get('location', ''),
        job_data.get('source', '')
    ]
    
    # Create a string from key fields
    hash_string = '|'.join(str(field).lower() for field in key_fields)
    
    # Generate SHA-256 hash
    return hashlib.sha256(hash_string.encode()).hexdigest()


def is_valid_url(url: str) -> bool:
    """Check if a URL is valid."""
    if not url or url == "Not specified":
        return False
    
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False


def parse_salary_range(salary_text: str) -> Dict[str, Any]:
    """Parse salary text to extract min, max, and currency."""
    if not salary_text or salary_text == "Not specified":
        return {"min": None, "max": None, "currency": None, "period": None}
    
    # Common salary patterns
    patterns = [
        # "8-15 LPA" or "8 to 15 LPA"
        r'(\d+(?:\.\d+)?)\s*[-–—to]+\s*(\d+(?:\.\d+)?)\s*(LPA|LPA|Lakh|Lakhs)',
        # "₹50000 - ₹80000" or "50000 - 80000"
        r'[₹$]?(\d+(?:,\d+)*)\s*[-–—to]+\s*[₹$]?(\d+(?:,\d+)*)',
        # "50K - 80K" or "50k - 80k"
        r'(\d+)K\s*[-–—to]+\s*(\d+)K',
        # "50000 per month" or "50000/month"
        r'(\d+(?:,\d+)*)\s*(?:per\s+)?(month|year|annum)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, salary_text, re.IGNORECASE)
        if match:
            if len(match.groups()) == 4:  # LPA pattern
                min_val, max_val, unit, period = match.groups()
                return {
                    "min": float(min_val),
                    "max": float(max_val),
                    "currency": "INR",
                    "period": "year"
                }
            elif len(match.groups()) == 2:  # Range pattern
                min_val, max_val = match.groups()
                return {
                    "min": int(min_val.replace(',', '')),
                    "max": int(max_val.replace(',', '')),
                    "currency": "INR",
                    "period": "month"
                }
    
    return {"min": None, "max": None, "currency": None, "period": None}


def extract_skills_from_text(text: str) -> List[str]:
    """Extract skills from text content."""
    if not text:
        return []
    
    # Common programming and technical skills
    common_skills = [
        # Programming Languages
        "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "Go", "Rust", "PHP", "Ruby",
        "Swift", "Kotlin", "Scala", "R", "MATLAB", "Perl", "Shell", "Bash", "PowerShell",
        
        # Frameworks and Libraries
        "React", "Angular", "Vue", "Node.js", "Express", "Django", "Flask", "Spring", "Laravel",
        "ASP.NET", "FastAPI", "Fastify", "NestJS", "Next.js", "Nuxt.js", "Svelte",
        
        # Databases
        "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch", "Cassandra", "DynamoDB",
        "SQLite", "Oracle", "SQL Server", "MariaDB", "Neo4j", "InfluxDB",
        
        # Cloud and DevOps
        "AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Ansible", "Jenkins",
        "GitLab CI", "GitHub Actions", "CircleCI", "Travis CI", "Vagrant", "Puppet", "Chef",
        
        # Data Science and ML
        "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "Matplotlib", "Seaborn",
        "Jupyter", "Apache Spark", "Hadoop", "Kafka", "Airflow", "MLflow", "Kubeflow",
        
        # Other Technologies
        "Git", "SVN", "REST API", "GraphQL", "gRPC", "WebSocket", "Microservices",
        "Serverless", "Blockchain", "IoT", "Mobile Development", "Web Development"
    ]
    
    # Find skills in text
    found_skills = []
    text_lower = text.lower()
    
    for skill in common_skills:
        if skill.lower() in text_lower:
            found_skills.append(skill)
    
    # Limit to top 10 skills
    return found_skills[:10]


def normalize_company_name(company_name: str) -> str:
    """Normalize company name by removing common suffixes and formatting."""
    if not company_name:
        return ""
    
    # Remove common company suffixes
    suffixes = [
        " Ltd", " Limited", " Pvt Ltd", " Private Limited", " Inc", " Corporation",
        " Corp", " LLC", " LLP", " Company", " Co", " & Co", " Associates",
        " Solutions", " Technologies", " Systems", " Services", " Group"
    ]
    
    normalized = company_name.strip()
    
    for suffix in suffixes:
        if normalized.endswith(suffix):
            normalized = normalized[:-len(suffix)]
            break
    
    return normalized.strip()


def normalize_location(location: str) -> str:
    """Normalize location names."""
    if not location:
        return ""
    
    # Common location mappings
    location_mappings = {
        "bengaluru": "Bangalore",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai",
        "gurugram": "Gurgaon",
        "ncr": "Delhi NCR",
        "delhi ncr": "Delhi NCR",
        "national capital region": "Delhi NCR"
    }
    
    normalized = location.lower().strip()
    
    for old_name, new_name in location_mappings.items():
        if normalized == old_name:
            return new_name
    
    # Capitalize first letter of each word
    return location.strip().title()


def calculate_scraping_metrics(jobs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calculate comprehensive scraping metrics."""
    if not jobs:
        return {
            "total_jobs": 0,
            "unique_companies": 0,
            "unique_locations": 0,
            "jobs_by_source": {},
            "average_jobs_per_company": 0,
            "top_companies": [],
            "top_locations": []
        }
    
    # Basic counts
    total_jobs = len(jobs)
    
    # Unique companies and locations
    companies = set()
    locations = set()
    source_counts = {}
    
    for job in jobs:
        if job.get('company'):
            companies.add(job['company'])
        
        if job.get('location'):
            locations.add(job['location'])
        
        source = job.get('source', 'unknown')
        source_counts[source] = source_counts.get(source, 0) + 1
    
    # Company frequency
    company_counts = {}
    for job in jobs:
        company = job.get('company')
        if company:
            company_counts[company] = company_counts.get(company, 0) + 1
    
    # Top companies (by job count)
    top_companies = sorted(company_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    # Location frequency
    location_counts = {}
    for job in jobs:
        location = job.get('location')
        if location:
            location_counts[location] = location_counts.get(location, 0) + 1
    
    # Top locations (by job count)
    top_locations = sorted(location_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    return {
        "total_jobs": total_jobs,
        "unique_companies": len(companies),
        "unique_locations": len(locations),
        "jobs_by_source": source_counts,
        "average_jobs_per_company": total_jobs / len(companies) if companies else 0,
        "top_companies": [{"company": company, "count": count} for company, count in top_companies],
        "top_locations": [{"location": location, "count": count} for location, count in top_locations]
    }


def format_duration(seconds: float) -> str:
    """Format duration in human-readable format."""
    if seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f} minutes"
    else:
        hours = seconds / 3600
        return f"{hours:.1f} hours"


def is_recent_timestamp(timestamp: str, hours: int = 24) -> bool:
    """Check if a timestamp is recent (within specified hours)."""
    try:
        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        now = datetime.utcnow()
        threshold = now - timedelta(hours=hours)
        return dt >= threshold
    except Exception:
        return False


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe file operations."""
    # Remove or replace invalid characters
    sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove extra spaces and dots
    sanitized = re.sub(r'\s+', ' ', sanitized).strip()
    sanitized = sanitized.rstrip('.')
    return sanitized[:255]  # Limit length

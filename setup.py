#!/usr/bin/env python3
"""Setup script for Python Job Scraper."""

from setuptools import setup, find_packages
import os

# Read README for long description
def read_readme():
    """Read README.md file."""
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Python Job Scraper - A comprehensive job scraping pipeline"

# Read requirements
def read_requirements():
    """Read requirements.txt file."""
    req_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

setup(
    name="python-job-scraper",
    version="1.0.0",
    description="A comprehensive job scraping pipeline for Naukri and LinkedIn with FastAPI backend",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    author="Job Scraper Team",
    author_email="team@jobscraper.com",
    url="https://github.com/yourusername/python-job-scraper",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Data Scientists",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet :: WWW/HTTP :: Browsers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Database :: Database Engines",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.10",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "black",
            "isort",
            "flake8",
            "pytest",
            "pytest-asyncio",
            "pytest-mock",
            "httpx",
        ],
        "docker": [
            "docker",
            "docker-compose",
        ],
    },
    entry_points={
        "console_scripts": [
            "job-scraper=job_scraper.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords=[
        "job-scraping",
        "web-scraping",
        "playwright",
        "fastapi",
        "mongodb",
        "naukri",
        "linkedin",
        "python",
        "automation",
        "data-collection",
    ],
    project_urls={
        "Bug Reports": "https://github.com/yourusername/python-job-scraper/issues",
        "Source": "https://github.com/yourusername/python-job-scraper",
        "Documentation": "https://github.com/yourusername/python-job-scraper#readme",
    },
)

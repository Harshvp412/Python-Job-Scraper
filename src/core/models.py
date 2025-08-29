#!/usr/bin/env python3
"""Data models for the job scraping system."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class Job(BaseModel):
    """Job data model."""
    
    title: str = Field(..., max_length=200, description="Job title")
    company: str = Field(..., max_length=100, description="Company name")
    location: str = Field(..., max_length=100, description="Job location")
    experience: str = Field(default="Not specified", max_length=100, description="Experience level")
    salary: str = Field(default="Not specified", max_length=100, description="Salary range")
    skills: List[str] = Field(default=[], max_items=10, description="Required skills")
    posted_date: str = Field(default="Not specified", max_length=100, description="Posted date")
    job_url: str = Field(..., description="Job URL")
    source: str = Field(..., description="Source platform (naukri, linkedin)")
    scraped_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat(), description="Scraping timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "title": "Python Developer",
                "company": "Tech Corp",
                "location": "Bangalore",
                "experience": "2-5 years",
                "salary": "8-15 LPA",
                "skills": ["Python", "Django", "React"],
                "posted_date": "2024-01-15",
                "job_url": "https://example.com/job/123",
                "source": "naukri",
                "scraped_at": "2024-01-15T10:30:00Z"
            }
        }


class JobResponse(BaseModel):
    """Job response model for API."""
    
    id: str = Field(..., description="Job ID")
    title: str = Field(..., description="Job title")
    company: str = Field(..., description="Company name")
    location: str = Field(..., description="Job location")
    experience: str = Field(..., description="Experience level")
    salary: str = Field(..., description="Salary range")
    skills: List[str] = Field(..., description="Required skills")
    posted_date: str = Field(..., description="Posted date")
    job_url: str = Field(..., description="Job URL")
    source: str = Field(..., description="Source platform")
    scraped_at: str = Field(..., description="Scraping timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "title": "Python Developer",
                "company": "Tech Corp",
                "location": "Bangalore",
                "experience": "2-5 years",
                "salary": "8-15 LPA",
                "skills": ["Python", "Django", "React"],
                "posted_date": "2024-01-15",
                "job_url": "https://example.com/job/123",
                "source": "naukri",
                "scraped_at": "2024-01-15T10:30:00Z"
            }
        }


class JobSearchRequest(BaseModel):
    """Job search request model."""
    
    query: Optional[str] = Field(default="", description="Search query")
    source: Optional[str] = Field(default="", description="Source platform filter")
    company: Optional[str] = Field(default="", description="Company filter")
    location: Optional[str] = Field(default="", description="Location filter")
    limit: Optional[int] = Field(default=100, ge=1, le=1000, description="Maximum results")
    
    class Config:
        schema_extra = {
            "example": {
                "query": "python developer",
                "source": "naukri",
                "company": "Tech Corp",
                "location": "Bangalore",
                "limit": 50
            }
        }


class ScrapingStats(BaseModel):
    """Scraping statistics model."""
    
    total_jobs: int = Field(..., description="Total jobs in database")
    unique_companies: int = Field(..., description="Unique companies")
    unique_locations: int = Field(..., description="Unique locations")
    jobs_by_source: dict = Field(..., description="Jobs count by source platform")
    last_scraped: Optional[str] = Field(default=None, description="Last scraping timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "total_jobs": 2500,
                "unique_companies": 150,
                "unique_locations": 25,
                "jobs_by_source": {
                    "naukri": 1200,
                    "linkedin": 1300
                },
                "last_scraped": "2024-01-15T10:30:00Z"
            }
        }


class PipelineStatus(BaseModel):
    """Pipeline status model."""
    
    status: str = Field(..., description="Pipeline status")
    message: str = Field(..., description="Status message")
    timestamp: str = Field(..., description="Status timestamp")
    details: Optional[dict] = Field(default=None, description="Additional details")
    
    class Config:
        schema_extra = {
            "example": {
                "status": "running",
                "message": "Pipeline is currently running",
                "timestamp": "2024-01-15T10:30:00Z",
                "details": {
                    "current_phase": "naukri_scraping",
                    "jobs_scraped": 500
                }
            }
        }


class ErrorResponse(BaseModel):
    """Error response model."""
    
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Error details")
    timestamp: str = Field(..., description="Error timestamp")
    
    class Config:
        schema_extra = {
            "example": {
                "error": "Database connection failed",
                "detail": "Could not connect to MongoDB",
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }

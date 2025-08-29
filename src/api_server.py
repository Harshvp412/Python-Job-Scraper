#!/usr/bin/env python3
"""FastAPI server for the Job Scraper application."""

import uvicorn
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import asyncio

# Import our modules
from core.database import DatabaseManager
from core.models import Job

# Create FastAPI app
app = FastAPI(
    title="Job Scraper API",
    description="API for accessing scraped job data from Naukri and LinkedIn",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Job Scraper API is running!",
        "version": "1.0.0",
        "endpoints": {
            "jobs": "/jobs - Get all jobs with filtering",
            "jobs_by_source": "/jobs/source/{source} - Get jobs by source (naukri/linkedin)",
            "companies": "/companies - Get unique companies",
            "locations": "/locations - Get unique locations",
            "stats": "/stats - Get database statistics",
            "health": "/health - Health check"
        },
        "usage": "First run the scraper: python src/main.py, then access this API"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    try:
        db = DatabaseManager()
        await db.connect()
        await db.disconnect()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.get("/jobs")
async def get_jobs(
    limit: int = Query(100, description="Maximum number of jobs to return"),
    source: Optional[str] = Query(None, description="Filter by source (naukri/linkedin)"),
    company: Optional[str] = Query(None, description="Filter by company name"),
    location: Optional[str] = Query(None, description="Filter by location")
):
    """Get jobs with optional filtering."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        # Use the search_jobs method with filters
        jobs = await db.search_jobs(
            query="",
            source=source,
            company=company,
            location=location,
            limit=limit
        )
        await db.disconnect()
        
        return {
            "jobs": jobs,
            "count": len(jobs),
            "filters_applied": {"source": source, "company": company, "location": location},
            "limit": limit
        }
    except Exception as e:
        return {"error": f"Failed to fetch jobs: {str(e)}"}

@app.get("/jobs/source/{source}")
async def get_jobs_by_source(
    source: str,
    limit: int = Query(100, description="Maximum number of jobs to return")
):
    """Get jobs by specific source (naukri or linkedin)."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        jobs = await db.search_jobs(source=source.lower(), limit=limit)
        await db.disconnect()
        
        return {
            "source": source,
            "jobs": jobs,
            "count": len(jobs),
            "limit": limit
        }
    except Exception as e:
        return {"error": f"Failed to fetch jobs from {source}: {str(e)}"}

@app.get("/companies")
async def get_companies(limit: int = Query(100, description="Maximum number of companies to return")):
    """Get unique companies from the database."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        # Get unique companies using the database method
        companies = await db.get_companies(limit=limit)
        await db.disconnect()
        
        return {
            "companies": companies,
            "count": len(companies),
            "limit": limit
        }
    except Exception as e:
        return {"error": f"Failed to fetch companies: {str(e)}"}

@app.get("/locations")
async def get_locations(limit: int = Query(100, description="Maximum number of locations to return")):
    """Get unique locations from the database."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        # Get unique locations using the database method
        locations = await db.get_locations(limit=limit)
        await db.disconnect()
        
        return {
            "locations": locations,
            "count": len(locations),
            "limit": limit
        }
    except Exception as e:
        return {"error": f"Failed to fetch locations: {str(e)}"}

@app.get("/stats")
async def get_stats():
    """Get database statistics."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        stats = await db.get_database_stats()
        await db.disconnect()
        
        return {
            "database_stats": stats,
            "message": "Statistics retrieved successfully"
        }
    except Exception as e:
        return {"error": f"Failed to fetch stats: {str(e)}"}

@app.get("/search")
async def search_jobs(
    q: str = Query(..., description="Search query"),
    limit: int = Query(100, description="Maximum number of jobs to return")
):
    """Search jobs by text query."""
    try:
        db = DatabaseManager()
        await db.connect()
        
        # Use the search_jobs method
        jobs = await db.search_jobs(query=q, limit=limit)
        await db.disconnect()
        
        return {
            "query": q,
            "jobs": jobs,
            "count": len(jobs),
            "limit": limit
        }
    except Exception as e:
        return {"error": f"Search failed: {str(e)}"}

if __name__ == "__main__":
    print("🚀 Starting Job Scraper API Server...")
    print("📊 Make sure you have scraped some jobs first: python src/main.py")
    print("🌐 API will be available at: http://localhost:8000")
    print("📚 Interactive docs at: http://localhost:8000/docs")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )

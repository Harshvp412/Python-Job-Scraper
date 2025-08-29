"""Unit tests for data models."""

import pytest
from datetime import datetime
from job_scraper.models import Job, JobTag, JobFilters, JobResponse, ScrapingStats


class TestJobTag:
    """Test JobTag model."""
    
    def test_job_tag_creation(self):
        """Test creating a JobTag instance."""
        tag = JobTag(name="python", category="programming")
        
        assert tag.name == "python"
        assert tag.category == "programming"
        assert tag.created_at is not None
    
    def test_tag_name_cleaning(self):
        """Test that tag names are cleaned properly."""
        tag = JobTag(name="  Python  ", category="programming")
        
        assert tag.name == "python"
    
    def test_tag_validation(self):
        """Test tag validation."""
        with pytest.raises(ValueError):
            JobTag(name="", category="programming")


class TestJob:
    """Test Job model."""
    
    def test_job_creation(self):
        """Test creating a Job instance."""
        job = Job(
            title="Python Developer",
            company="Tech Corp",
            location="Remote",
            job_url="https://example.com/job",
            source="naukri"
        )
        
        assert job.title == "Python Developer"
        assert job.company == "Tech Corp"
        assert job.location == "Remote"
        assert job.source == "naukri"
        assert job.is_remote is False
        assert job.scraped_at is not None
    
    def test_text_field_cleaning(self):
        """Test that text fields are cleaned properly."""
        job = Job(
            title="  Python Developer  ",
            company="  Tech Corp  ",
            location="  Remote  ",
            job_url="https://example.com/job",
            source="naukri"
        )
        
        assert job.title == "Python Developer"
        assert job.company == "Tech Corp"
        assert job.location == "Remote"
    
    def test_tags_cleaning(self):
        """Test that tags are cleaned and normalized."""
        job = Job(
            title="Python Developer",
            company="Tech Corp",
            location="Remote",
            tags=["  Python  ", "  Django  ", ""],
            job_url="https://example.com/job",
            source="naukri"
        )
        
        assert job.tags == ["python", "django"]
    
    def test_derive_remote_status(self):
        """Test remote status derivation."""
        # Remote job
        remote_job = Job(
            title="Remote Python Developer",
            company="Tech Corp",
            location="Anywhere",
            tags=["python", "remote"],
            job_url="https://example.com/job",
            source="naukri"
        )
        
        assert remote_job.derive_remote_status() is True
        
        # Non-remote job
        office_job = Job(
            title="Python Developer",
            company="Tech Corp",
            location="New York",
            tags=["python"],
            job_url="https://example.com/job",
            source="naukri"
        )
        
        assert office_job.derive_remote_status() is False
    
    def test_salary_parsing(self):
        """Test salary parsing."""
        job = Job(
            title="Python Developer",
            company="Tech Corp",
            location="Remote",
            salary="$80,000 - $120,000 per year",
            job_url="https://example.com/job",
            source="naukri"
        )
        
        # Basic validation that salary is stored
        assert job.salary == "$80,000 - $120,000 per year"


class TestJobFilters:
    """Test JobFilters model."""
    
    def test_job_filters_creation(self):
        """Test creating JobFilters instance."""
        filters = JobFilters(
            source="naukri",
            company="Tech Corp",
            remote=True
        )
        
        assert filters.source == "naukri"
        assert filters.company == "Tech Corp"
        assert filters.remote is True
    
    def test_job_filters_defaults(self):
        """Test JobFilters default values."""
        filters = JobFilters()
        
        assert filters.source is None
        assert filters.company is None
        assert filters.remote is None


class TestJobResponse:
    """Test JobResponse model."""
    
    def test_job_response_creation(self):
        """Test creating JobResponse instance."""
        jobs = [
            Job(
                title="Python Developer",
                company="Tech Corp",
                location="Remote",
                job_url="https://example.com/job1",
                source="naukri"
            ),
            Job(
                title="Python Engineer",
                company="Tech Corp",
                location="Remote",
                job_url="https://example.com/job2",
                source="naukri"
            )
        ]
        
        response = JobResponse(
            jobs=jobs,
            total=2,
            page=1,
            per_page=50,
            has_next=False,
            has_prev=False
        )
        
        assert response.jobs == jobs
        assert response.total == 2
        assert response.page == 1
        assert response.per_page == 50
        assert response.has_next is False
        assert response.has_prev is False


class TestScrapingStats:
    """Test ScrapingStats model."""
    
    def test_scraping_stats_creation(self):
        """Test creating ScrapingStats instance."""
        start_time = datetime.utcnow()
        stats = ScrapingStats(
            source="naukri",
            total_jobs=100,
            new_jobs=80,
            updated_jobs=20,
            failed_jobs=0,
            start_time=start_time
        )
        
        assert stats.source == "naukri"
        assert stats.total_jobs == 100
        assert stats.new_jobs == 80
        assert stats.updated_jobs == 20
        assert stats.failed_jobs == 0
        assert stats.start_time == start_time
        assert stats.end_time is None
        assert stats.duration_seconds is None

#!/usr/bin/env python3
"""Test file for Job Scraping Pipeline."""

import asyncio
import sys
import os
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

import pytest
from pipeline.job_pipeline import JobScrapingPipeline
from core.database import DatabaseManager


class TestJobPipeline:
    """Test class for Job Scraping Pipeline."""
    
    @pytest.fixture
    async def pipeline(self):
        """Create a pipeline instance for testing."""
        pipeline = JobScrapingPipeline()
        yield pipeline
    
    @pytest.fixture
    async def db_manager(self):
        """Create a database manager instance for testing."""
        db_manager = DatabaseManager()
        await db_manager.connect()
        yield db_manager
        await db_manager.disconnect()
    
    @pytest.mark.asyncio
    async def test_pipeline_initialization(self, pipeline):
        """Test pipeline initialization."""
        assert pipeline is not None
        assert hasattr(pipeline, 'run_pipeline')
    
    @pytest.mark.asyncio
    async def test_database_connection(self, db_manager):
        """Test database connection."""
        assert db_manager.client is not None
        # Test basic database operations
        stats = await db_manager.get_stats()
        assert isinstance(stats, dict)
    
    @pytest.mark.asyncio
    async def test_small_scale_pipeline(self, pipeline):
        """Test pipeline with small target."""
        # Test with a very small target first
        results = await pipeline.run_pipeline(target_jobs_per_platform=10)
        assert isinstance(results, dict)
        assert 'naukri_jobs' in results
        assert 'linkedin_jobs' in results
        assert 'total_scraped' in results
        assert 'saved_to_db' in results
        
        # Should get some jobs
        assert results['total_scraped'] > 0
    
    @pytest.mark.asyncio
    async def test_medium_scale_pipeline(self, pipeline):
        """Test pipeline with medium target."""
        # Test with a medium target
        results = await pipeline.run_pipeline(target_jobs_per_platform=50)
        assert isinstance(results, dict)
        assert results['total_scraped'] > 0
        
        # Should get close to target
        assert results['total_scraped'] >= 25  # At least half of target
    
    @pytest.mark.asyncio
    async def test_large_scale_pipeline(self, pipeline):
        """Test pipeline with large target."""
        # Test with a large target
        results = await pipeline.run_pipeline(target_jobs_per_platform=100)
        assert isinstance(results, dict)
        assert results['total_scraped'] > 0
        
        # Should get a significant number of jobs
        assert results['total_scraped'] >= 50  # At least half of target


async def run_basic_tests():
    """Run basic tests without pytest."""
    print("🧪 Running Basic Pipeline Tests")
    print("=" * 50)
    
    try:
        pipeline = JobScrapingPipeline()
        
        print("✅ Pipeline initialized successfully")
        
        # Test with small target first
        print("🔍 Testing small-scale pipeline (10 jobs per platform)...")
        results = await pipeline.run_pipeline(target_jobs_per_platform=10)
        
        print(f"📊 Results: {results}")
        print(f"   Naukri: {results.get('naukri_jobs', 0)} jobs")
        print(f"   LinkedIn: {results.get('linkedin_jobs', 0)} jobs")
        print(f"   Total: {results.get('total_scraped', 0)} jobs")
        print(f"   Saved to DB: {results.get('saved_to_db', 0)} jobs")
        
        print("✅ Tests completed successfully")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(run_basic_tests())

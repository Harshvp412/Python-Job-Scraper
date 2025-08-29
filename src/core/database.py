#!/usr/bin/env python3
"""Database manager for MongoDB operations."""

import os
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient
from loguru import logger


class DatabaseManager:
    """Manages MongoDB database connections and operations."""
    
    def __init__(self):
        self.client: Optional[AsyncIOMotorClient] = None
        self.database = None
        self.jobs_collection = None
        
        # Get database configuration from environment variables
        self.mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        self.database_name = os.getenv("DATABASE_NAME", "job_scraper")
    
    async def connect(self):
        """Connect to MongoDB database."""
        try:
            self.client = AsyncIOMotorClient(self.mongodb_uri)
            self.database = self.client[self.database_name]
            self.jobs_collection = self.database.jobs
            
            # Test the connection
            await self.client.admin.command('ping')
            logger.info(f"Connected to MongoDB: {self.database_name}")
            
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
    
    async def disconnect(self):
        """Disconnect from MongoDB database."""
        if self.client:
            self.client.close()
            logger.info("Disconnected from MongoDB")
    
    async def get_database_stats(self) -> dict:
        """Get database statistics."""
        try:
            if self.database is None or self.jobs_collection is None:
                return {}
            
            stats = {
                "total_jobs": await self.jobs_collection.count_documents({}),
                "unique_companies": len(await self.jobs_collection.distinct("company")),
                "unique_locations": len(await self.jobs_collection.distinct("location")),
                "jobs_by_source": {}
            }
            
            # Get jobs count by source
            pipeline = [
                {"$group": {"_id": "$source", "count": {"$sum": 1}}}
            ]
            
            async for doc in self.jobs_collection.aggregate(pipeline):
                stats["jobs_by_source"][doc["_id"]] = doc["count"]
            
            return stats
            
        except Exception as e:
            logger.error(f"Error getting database stats: {e}")
            return {}
    
    async def search_jobs(self, query: str = "", source: str = "", 
                         company: str = "", location: str = "", limit: int = 100) -> list:
        """Search jobs with filters."""
        try:
            if self.jobs_collection is None:
                return []
            
            # Build search filter
            filter_dict = {}
            
            if query:
                filter_dict["$text"] = {"$search": query}
            
            if source:
                filter_dict["source"] = source
            
            if company:
                filter_dict["company"] = {"$regex": company, "$options": "i"}
            
            if location:
                filter_dict["location"] = {"$regex": location, "$options": "i"}
            
            # Execute search
            cursor = self.jobs_collection.find(filter_dict).limit(limit)
            jobs = await cursor.to_list(length=limit)
            
            # Convert MongoDB ObjectIds to strings for JSON serialization
            for job in jobs:
                if "_id" in job:
                    job["_id"] = str(job["_id"])
            
            return jobs
            
        except Exception as e:
            logger.error(f"Error searching jobs: {e}")
            return []
    
    async def get_job_by_id(self, job_id: str) -> Optional[dict]:
        """Get a specific job by ID."""
        try:
            if self.jobs_collection is None:
                return None
            
            job = await self.jobs_collection.find_one({"_id": job_id})
            if job and "_id" in job:
                job["_id"] = str(job["_id"])
            return job
            
        except Exception as e:
            logger.error(f"Error getting job by ID: {e}")
            return None
    
    async def get_companies(self, limit: int = 100) -> list:
        """Get unique companies."""
        try:
            if self.jobs_collection is None:
                return []
            
            companies = await self.jobs_collection.distinct("company")
            return companies[:limit]
            
        except Exception as e:
            logger.error(f"Error getting companies: {e}")
            return []
    
    async def get_locations(self, limit: int = 100) -> list:
        """Get unique locations."""
        try:
            if self.jobs_collection is None:
                return []
            
            locations = await self.jobs_collection.distinct("location")
            return locations[:limit]
            
        except Exception as e:
            logger.error(f"Error getting locations: {e}")
            return []
    
    async def get_jobs_by_company(self, company: str, limit: int = 50) -> list:
        """Get jobs for a specific company."""
        try:
            if self.jobs_collection is None:
                return []
            
            cursor = self.jobs_collection.find({"company": company}).limit(limit)
            jobs = await cursor.to_list(length=limit)
            
            # Convert MongoDB ObjectIds to strings for JSON serialization
            for job in jobs:
                if "_id" in job:
                    job["_id"] = str(job["_id"])
            
            return jobs
            
        except Exception as e:
            logger.error(f"Error getting jobs by company: {e}")
            return []
    
    async def get_jobs_by_location(self, location: str, limit: int = 50) -> list:
        """Get jobs for a specific location."""
        try:
            if self.jobs_collection is None:
                return []
            
            cursor = self.jobs_collection.find({"location": location}).limit(limit)
            jobs = await cursor.to_list(length=limit)
            
            # Convert MongoDB ObjectIds to strings for JSON serialization
            for job in jobs:
                if "_id" in job:
                    job["_id"] = str(job["_id"])
            
            return jobs
            
        except Exception as e:
            logger.error(f"Error getting jobs by location: {e}")
            return []
    
    async def get_recent_jobs(self, hours: int = 24, limit: int = 100) -> list:
        """Get recently scraped jobs."""
        try:
            if self.jobs_collection is None:
                return []
            
            from datetime import datetime, timedelta
            
            # Calculate time threshold
            threshold = datetime.utcnow() - timedelta(hours=hours)
            
            # Find recent jobs
            cursor = self.jobs_collection.find({
                "scraped_at": {"$gte": threshold.isoformat()}
            }).sort("scraped_at", -1).limit(limit)
            
            jobs = await cursor.to_list(length=limit)
            
            # Convert MongoDB ObjectIds to strings for JSON serialization
            for job in jobs:
                if "_id" in job:
                    job["_id"] = str(job["_id"])
            
            return jobs
            
        except Exception as e:
            logger.error(f"Error getting recent jobs: {e}")
            return []
    
    async def create_indexes(self):
        """Create database indexes for better performance."""
        try:
            if self.jobs_collection is None:
                return
            
            # Create indexes
            await self.jobs_collection.create_index("source")
            await self.jobs_collection.create_index("company")
            await self.jobs_collection.create_index("location")
            await self.jobs_collection.create_index("scraped_at")
            
            # Create text index for search
            await self.jobs_collection.create_index([
                ("title", "text"),
                ("company", "text"),
                ("location", "text")
            ])
            
            logger.info("Database indexes created successfully")
            
        except Exception as e:
            logger.error(f"Error creating indexes: {e}")
    
    async def cleanup_old_jobs(self, days: int = 30):
        """Clean up old jobs to free up space."""
        try:
            if self.jobs_collection is None:
                return
            
            from datetime import datetime, timedelta
            
            # Calculate cutoff date
            cutoff = datetime.utcnow() - timedelta(days=days)
            
            # Delete old jobs
            result = await self.jobs_collection.delete_many({
                "scraped_at": {"$lt": cutoff.isoformat()}
            })
            
            logger.info(f"Cleaned up {result.deleted_count} old jobs")
            
        except Exception as e:
            logger.error(f"Error cleaning up old jobs: {e}")


# Global database manager instance
db_manager = DatabaseManager()

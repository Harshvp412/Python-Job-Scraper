#!/usr/bin/env python3
"""Database configuration and initialization for the Job Scraper."""

import os
from typing import Dict, Any, Optional
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING, DESCENDING, TEXT
from loguru import logger


class DatabaseConfig:
    """Database configuration manager."""
    
    def __init__(self):
        self.mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        self.database_name = os.getenv("DATABASE_NAME", "job_scraper")
        self.max_connections = int(os.getenv("DATABASE_MAX_CONNECTIONS", "100"))
        self.timeout_ms = int(os.getenv("DATABASE_TIMEOUT_MS", "5000"))
        
        # Connection options
        self.connection_options = {
            "maxPoolSize": self.max_connections,
            "serverSelectionTimeoutMS": self.timeout_ms,
            "connectTimeoutMS": self.timeout_ms,
            "socketTimeoutMS": self.timeout_ms,
            "retryWrites": True,
            "w": "majority"
        }
    
    def get_connection_string(self) -> str:
        """Get MongoDB connection string."""
        return self.mongodb_uri
    
    def get_database_name(self) -> str:
        """Get database name."""
        return self.database_name
    
    def get_connection_options(self) -> Dict[str, Any]:
        """Get connection options."""
        return self.connection_options


class DatabaseInitializer:
    """Database initializer for setting up collections and indexes."""
    
    def __init__(self, client: AsyncIOMotorClient, database_name: str):
        self.client = client
        self.database = client[database_name]
        self.database_name = database_name
    
    async def create_collections(self):
        """Create necessary collections if they don't exist."""
        collections = [
            "jobs", "companies", "locations", "tags", "statistics",
            "scraping_logs", "error_logs", "performance_metrics"
        ]
        
        for collection_name in collections:
            try:
                # Create collection if it doesn't exist
                await self.database.create_collection(collection_name)
                logger.info(f"Created collection: {collection_name}")
            except Exception as e:
                # Collection might already exist
                logger.debug(f"Collection {collection_name} already exists: {e}")
    
    async def create_indexes(self):
        """Create database indexes for optimal performance."""
        try:
            # Jobs collection indexes
            jobs_collection = self.database.jobs
            
            # Primary indexes
            await jobs_collection.create_index([("source", ASCENDING), ("scraped_at", DESCENDING)])
            await jobs_collection.create_index([("company", ASCENDING), ("scraped_at", DESCENDING)])
            await jobs_collection.create_index([("location", ASCENDING), ("scraped_at", DESCENDING)])
            await jobs_collection.create_index([("tags", ASCENDING), ("scraped_at", DESCENDING)])
            
            # Search indexes
            await jobs_collection.create_index([("title", TEXT), ("description", TEXT)])
            await jobs_collection.create_index([("salary_min", ASCENDING), ("salary_max", ASCENDING)])
            
            # Deduplication indexes
            await jobs_collection.create_index([("job_url", ASCENDING)], unique=True)
            await jobs_collection.create_index([("title", ASCENDING), ("company", ASCENDING), ("location", ASCENDING)])
            
            # Performance indexes
            await jobs_collection.create_index([("scraped_at", DESCENDING)])
            await jobs_collection.create_index([("posted_date", DESCENDING)])
            await jobs_collection.create_index([("is_remote", ASCENDING)])
            
            # Companies collection indexes
            companies_collection = self.database.companies
            await companies_collection.create_index([("name", ASCENDING)], unique=True)
            await companies_collection.create_index([("industry", ASCENDING)])
            await companies_collection.create_index([("job_count", DESCENDING)])
            
            # Locations collection indexes
            locations_collection = self.database.locations
            await locations_collection.create_index([("name", ASCENDING)], unique=True)
            await locations_collection.create_index([("country", ASCENDING)])
            await locations_collection.create_index([("job_count", DESCENDING)])
            
            # Tags collection indexes
            tags_collection = self.database.tags
            await tags_collection.create_index([("name", ASCENDING)], unique=True)
            await tags_collection.create_index([("category", ASCENDING)])
            await tags_collection.create_index([("frequency", DESCENDING)])
            
            # Statistics collection indexes
            stats_collection = self.database.statistics
            await stats_collection.create_index([("source", ASCENDING), ("date", DESCENDING)])
            await stats_collection.create_index([("date", DESCENDING)])
            
            logger.info("Database indexes created successfully")
            
        except Exception as e:
            logger.error(f"Error creating database indexes: {e}")
            raise
    
    async def create_validation_rules(self):
        """Create validation rules for collections."""
        try:
            # Jobs collection validation
            jobs_validation = {
                "validator": {
                    "$jsonSchema": {
                        "bsonType": "object",
                        "required": ["title", "company", "source", "scraped_at"],
                        "properties": {
                            "title": {
                                "bsonType": "string",
                                "minLength": 1,
                                "maxLength": 200
                            },
                            "company": {
                                "bsonType": "string",
                                "minLength": 1,
                                "maxLength": 100
                            },
                            "source": {
                                "enum": ["naukri", "linkedin"]
                            },
                            "scraped_at": {
                                "bsonType": "date"
                            }
                        }
                    }
                },
                "validationLevel": "moderate",
                "validationAction": "warn"
            }
            
            # Apply validation rules
            await self.database.command({
                "collMod": "jobs",
                **jobs_validation
            })
            
            logger.info("Database validation rules created successfully")
            
        except Exception as e:
            logger.error(f"Error creating validation rules: {e}")
            # Don't raise here as validation rules are optional
    
    async def initialize_database(self):
        """Initialize the complete database setup."""
        try:
            logger.info(f"Initializing database: {self.database_name}")
            
            # Create collections
            await self.create_collections()
            
            # Create indexes
            await self.create_indexes()
            
            # Create validation rules
            await self.create_validation_rules()
            
            logger.info("Database initialization completed successfully")
            
        except Exception as e:
            logger.error(f"Database initialization failed: {e}")
            raise


class DatabaseHealthChecker:
    """Database health checker for monitoring connection and performance."""
    
    def __init__(self, client: AsyncIOMotorClient, database_name: str):
        self.client = client
        self.database = client[database_name]
        self.database_name = database_name
    
    async def check_connection(self) -> Dict[str, Any]:
        """Check database connection health."""
        try:
            # Ping the database
            await self.client.admin.command('ping')
            
            # Get database stats
            stats = await self.database.command('dbStats')
            
            # Get collection counts
            collections = await self.database.list_collection_names()
            collection_counts = {}
            
            for collection in collections:
                try:
                    count = await self.database[collection].count_documents({})
                    collection_counts[collection] = count
                except Exception:
                    collection_counts[collection] = 0
            
            return {
                "status": "healthy",
                "database": self.database_name,
                "collections": collections,
                "collection_counts": collection_counts,
                "storage_size": stats.get("storageSize", 0),
                "data_size": stats.get("dataSize", 0),
                "index_size": stats.get("indexSize", 0)
            }
            
        except Exception as e:
            return {
                "status": "unhealthy",
                "database": self.database_name,
                "error": str(e)
            }
    
    async def check_performance(self) -> Dict[str, Any]:
        """Check database performance metrics."""
        try:
            # Get current operations
            current_ops = await self.client.admin.command('currentOp')
            
            # Get database stats
            db_stats = await self.database.command('dbStats')
            
            # Get index usage stats
            index_stats = await self.database.command('collStats', 'jobs')
            
            return {
                "current_operations": len(current_ops.get("inprog", [])),
                "storage_size_mb": round(db_stats.get("storageSize", 0) / (1024 * 1024), 2),
                "data_size_mb": round(db_stats.get("dataSize", 0) / (1024 * 1024), 2),
                "index_size_mb": round(db_stats.get("indexSize", 0) / (1024 * 1024), 2),
                "index_count": len(index_stats.get("indexSizes", {})),
                "collection_count": db_stats.get("collections", 0)
            }
            
        except Exception as e:
            return {
                "error": str(e)
            }


# Export classes for easy access
__all__ = [
    "DatabaseConfig",
    "DatabaseInitializer", 
    "DatabaseHealthChecker"
]

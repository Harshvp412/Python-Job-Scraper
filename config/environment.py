#!/usr/bin/env python3
"""Environment-specific configuration for the Job Scraper."""

import os
from typing import Dict, Any
from pathlib import Path


class EnvironmentConfig:
    """Environment configuration manager."""
    
    def __init__(self):
        self.environment = os.getenv("ENVIRONMENT", "development").lower()
        self.base_dir = Path(__file__).parent.parent
        self.config_dir = self.base_dir / "config"
        self.logs_dir = self.base_dir / "logs"
        self.data_dir = self.base_dir / "data"
        
        # Create necessary directories
        self._create_directories()
    
    def _create_directories(self):
        """Create necessary directories if they don't exist."""
        directories = [self.logs_dir, self.data_dir]
        
        for directory in directories:
            directory.mkdir(exist_ok=True)
    
    def get_environment_config(self) -> Dict[str, Any]:
        """Get environment-specific configuration."""
        if self.environment == "production":
            return self._get_production_config()
        elif self.environment == "staging":
            return self._get_staging_config()
        elif self.environment == "testing":
            return self._get_testing_config()
        else:
            return self._get_development_config()
    
    def _get_development_config(self) -> Dict[str, Any]:
        """Development environment configuration."""
        return {
            "debug": True,
            "log_level": "DEBUG",
            "headless_mode": False,
            "scrape_delay": 2.0,
            "max_jobs_per_platform": 100,
            "enable_metrics": False,
            "enable_health_checks": True,
            "database": {
                "uri": "mongodb://localhost:27017/",
                "name": "job_scraper_dev",
                "max_connections": 10
            },
            "api": {
                "host": "127.0.0.1",
                "port": 8000,
                "reload": True,
                "workers": 1
            },
            "scraping": {
                "max_retries": 2,
                "max_pages_per_search": 5,
                "max_scrolls_per_search": 10
            }
        }
    
    def _get_testing_config(self) -> Dict[str, Any]:
        """Testing environment configuration."""
        return {
            "debug": False,
            "log_level": "INFO",
            "headless_mode": True,
            "scrape_delay": 1.0,
            "max_jobs_per_platform": 50,
            "enable_metrics": True,
            "enable_health_checks": True,
            "database": {
                "uri": "mongodb://localhost:27017/",
                "name": "job_scraper_test",
                "max_connections": 5
            },
            "api": {
                "host": "127.0.0.1",
                "port": 8001,
                "reload": False,
                "workers": 1
            },
            "scraping": {
                "max_retries": 1,
                "max_pages_per_search": 2,
                "max_scrolls_per_search": 5
            }
        }
    
    def _get_staging_config(self) -> Dict[str, Any]:
        """Staging environment configuration."""
        return {
            "debug": False,
            "log_level": "INFO",
            "headless_mode": True,
            "scrape_delay": 1.5,
            "max_jobs_per_platform": 500,
            "enable_metrics": True,
            "enable_health_checks": True,
            "database": {
                "uri": os.getenv("MONGODB_URI", "mongodb://localhost:27017/"),
                "name": "job_scraper_staging",
                "max_connections": 50
            },
            "api": {
                "host": "0.0.0.0",
                "port": 8000,
                "reload": False,
                "workers": 2
            },
            "scraping": {
                "max_retries": 3,
                "max_pages_per_search": 15,
                "max_scrolls_per_search": 30
            }
        }
    
    def _get_production_config(self) -> Dict[str, Any]:
        """Production environment configuration."""
        return {
            "debug": False,
            "log_level": "WARNING",
            "headless_mode": True,
            "scrape_delay": 1.0,
            "max_jobs_per_platform": 1000,
            "enable_metrics": True,
            "enable_health_checks": True,
            "database": {
                "uri": os.getenv("MONGODB_URI", "mongodb://localhost:27017/"),
                "name": "job_scraper_prod",
                "max_connections": 100
            },
            "api": {
                "host": "0.0.0.0",
                "port": 8000,
                "reload": False,
                "workers": 4
            },
            "scraping": {
                "max_retries": 3,
                "max_pages_per_search": 20,
                "max_scrolls_per_search": 50
            }
        }
    
    def get_logging_config(self) -> Dict[str, Any]:
        """Get logging configuration for current environment."""
        env_config = self.get_environment_config()
        
        return {
            "level": env_config["log_level"],
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            "file": str(self.logs_dir / f"job_scraper_{self.environment}.log"),
            "max_size": 10 * 1024 * 1024,  # 10MB
            "backup_count": 5,
            "console": True
        }
    
    def get_database_config(self) -> Dict[str, Any]:
        """Get database configuration for current environment."""
        env_config = self.get_environment_config()
        return env_config["database"]
    
    def get_api_config(self) -> Dict[str, Any]:
        """Get API configuration for current environment."""
        env_config = self.get_environment_config()
        return env_config["api"]
    
    def get_scraping_config(self) -> Dict[str, Any]:
        """Get scraping configuration for current environment."""
        env_config = self.get_environment_config()
        return env_config["scraping"]
    
    def is_production(self) -> bool:
        """Check if running in production environment."""
        return self.environment == "production"
    
    def is_development(self) -> bool:
        """Check if running in development environment."""
        return self.environment == "development"
    
    def is_testing(self) -> bool:
        """Check if running in testing environment."""
        return self.environment == "testing"
    
    def is_staging(self) -> bool:
        """Check if running in staging environment."""
        return self.environment == "staging"


class EnvironmentValidator:
    """Environment configuration validator."""
    
    @staticmethod
    def validate_environment():
        """Validate environment configuration."""
        required_vars = []
        
        # Check if we're in production
        if os.getenv("ENVIRONMENT") == "production":
            required_vars.extend([
                "MONGODB_URI",
                "DATABASE_NAME",
                "API_HOST",
                "API_PORT"
            ])
        
        # Check for required environment variables
        missing_vars = []
        for var in required_vars:
            if not os.getenv(var):
                missing_vars.append(var)
        
        if missing_vars:
            raise EnvironmentError(
                f"Missing required environment variables: {', '.join(missing_vars)}"
            )
        
        return True


# Global environment config instance
env_config = EnvironmentConfig()

# Export for easy access
__all__ = [
    "EnvironmentConfig",
    "EnvironmentValidator",
    "env_config"
]

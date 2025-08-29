#!/usr/bin/env python3
"""Configuration package for the Job Scraper application."""

from .settings import settings, get_scraper_config, get_database_config, get_api_config, get_logging_config
from .database import DatabaseConfig, DatabaseInitializer, DatabaseHealthChecker
from .environment import EnvironmentConfig, EnvironmentValidator, env_config

__all__ = [
    # Settings
    "settings",
    "get_scraper_config",
    "get_database_config", 
    "get_api_config",
    "get_logging_config",
    
    # Database
    "DatabaseConfig",
    "DatabaseInitializer",
    "DatabaseHealthChecker",
    
    # Environment
    "EnvironmentConfig",
    "EnvironmentValidator",
    "env_config"
]

# Version information
__version__ = "1.0.0"
__author__ = "Job Scraper Team"
__description__ = "Configuration management for the Job Scraper application"

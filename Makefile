.PHONY: help install test clean docker-build docker-run docker-stop lint format

# Default target
help:
	@echo "🚀 Python Job Scraper - Available Commands"
	@echo "=========================================="
	@echo ""
	@echo "📦 Setup & Installation:"
	@echo "  install          Install dependencies and setup environment"
	@echo "  install-dev      Install development dependencies"
	@echo "  setup            Complete setup including database initialization"
	@echo ""
	@echo "🧪 Testing:"
	@echo "  test             Run all tests"
	@echo "  test-fast        Run tests excluding slow ones"
	@echo "  test-cov         Run tests with coverage report"
	@echo ""
	@echo "🔧 Development:"
	@echo "  lint             Run code linting (flake8)"
	@echo "  format           Format code (black + isort)"
	@echo "  validate         Validate scrapers"
	@echo ""
	@echo "🐳 Docker:"
	@echo "  docker-build     Build Docker image"
	@echo "  docker-run       Run with Docker Compose"
	@echo "  docker-stop      Stop Docker services"
	@echo ""
	@echo "🧹 Maintenance:"
	@echo "  clean            Clean up temporary files"
	@echo "  logs             View application logs"
	@echo "  stats            Show scraping statistics"

# Installation
install:
	@echo "📦 Installing dependencies..."
	pip install -r requirements.txt
	@echo "🌐 Installing Playwright browsers..."
	playwright install chromium
	@echo "✅ Installation completed!"

install-dev: install
	@echo "🔧 Installing development dependencies..."
	pip install -e .
	@echo "✅ Development setup completed!"

setup: install
	@echo "🔧 Setting up environment..."
	@if [ ! -f .env ]; then cp env.example .env; echo "📝 Created .env file"; fi
	@mkdir -p logs data
	@echo "🗄️  Initializing database..."
	python -m job_scraper.cli init
	@echo "🔍 Validating scrapers..."
	python -m job_scraper.cli validate
	@echo "✅ Setup completed!"

# Testing
test:
	@echo "🧪 Running all tests..."
	pytest

test-fast:
	@echo "🧪 Running fast tests..."
	pytest -m "not slow"

test-cov:
	@echo "🧪 Running tests with coverage..."
	pytest --cov=job_scraper --cov-report=html

# Development
lint:
	@echo "🔍 Running code linting..."
	flake8 job_scraper/ tests/

format:
	@echo "🎨 Formatting code..."
	black job_scraper/ tests/
	isort job_scraper/ tests/

validate:
	@echo "🔍 Validating scrapers..."
	python -m job_scraper.cli validate

# Docker
docker-build:
	@echo "🐳 Building Docker image..."
	docker build -t job-scraper .

docker-run:
	@echo "🐳 Starting services with Docker Compose..."
	docker-compose up -d

docker-stop:
	@echo "🐳 Stopping Docker services..."
	docker-compose down

# Maintenance
clean:
	@echo "🧹 Cleaning up..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	@echo "✅ Cleanup completed!"

logs:
	@echo "📋 Viewing logs..."
	@if [ -f logs/job_scraper.log ]; then tail -f logs/job_scraper.log; else echo "No log file found"; fi

stats:
	@echo "📊 Showing statistics..."
	python -m job_scraper.cli stats

# Quick start commands
scrape:
	@echo "🚀 Starting job scraping..."
	python -m job_scraper.cli scrape-dynamic --source all --max-jobs 100

serve:
	@echo "🌐 Starting API server..."
	python -m job_scraper.cli serve --host 0.0.0.0 --port 8000

export:
	@echo "📤 Exporting jobs..."
	python -m job_scraper.cli export --format json --output jobs_export.json

# Database operations
db-init:
	@echo "🗄️  Initializing database..."
	python -m job_scraper.cli init

db-stats:
	@echo "📊 Database statistics..."
	python -m job_scraper.cli stats

# Production commands
prod-build:
	@echo "🏗️  Building for production..."
	docker build -t job-scraper:latest .
	@echo "✅ Production build completed!"

prod-deploy:
	@echo "🚀 Deploying to production..."
	docker-compose -f docker-compose.prod.yml up -d
	@echo "✅ Production deployment completed!"

# Monitoring
health:
	@echo "🏥 Checking system health..."
	@curl -s http://localhost:8000/health || echo "❌ API not responding"
	@echo "📊 Checking MongoDB..."
	@python -c "from job_scraper.database import db_manager; import asyncio; asyncio.run(db_manager.connect())" 2>/dev/null && echo "✅ MongoDB: OK" || echo "❌ MongoDB: Failed"

# Backup and restore
backup:
	@echo "💾 Creating database backup..."
	@if command -v mongodump >/dev/null 2>&1; then \
		mongodump --db job_scraper --out backup_$(date +%Y%m%d_%H%M%S); \
		echo "✅ Backup completed!"; \
	else \
		echo "❌ mongodump not found. Please install MongoDB tools."; \
	fi

restore:
	@echo "📥 Restoring database from backup..."
	@if [ -z "$(BACKUP_DIR)" ]; then \
		echo "❌ Please specify backup directory: make restore BACKUP_DIR=backup_20240101_120000"; \
		exit 1; \
	fi
	@if command -v mongorestore >/dev/null 2>&1; then \
		mongorestore --db job_scraper $(BACKUP_DIR)/job_scraper; \
		echo "✅ Restore completed!"; \
	else \
		echo "❌ mongorestore not found. Please install MongoDB tools."; \
	fi

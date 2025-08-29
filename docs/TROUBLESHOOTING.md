# 🚨 Troubleshooting Guide

## Overview

This guide covers common issues you might encounter while using the Job Scraper application and provides step-by-step solutions to resolve them.

## 🔍 Quick Diagnostic

Before diving into specific issues, run this quick diagnostic:

```bash
# Check system status
python -c "
import sys
print(f'Python version: {sys.version}')
print(f'Python path: {sys.executable}')
"

# Check if dependencies are installed
python -c "
try:
    import playwright
    print('✅ Playwright installed')
except ImportError:
    print('❌ Playwright not installed')

try:
    import motor
    print('✅ Motor (MongoDB) installed')
except ImportError:
    print('❌ Motor not installed')

try:
    import fastapi
    print('✅ FastAPI installed')
except ImportError:
    print('❌ FastAPI not installed')
"

# Check MongoDB connection
python -c "
import asyncio
try:
    from motor.motor_asyncio import AsyncIOMotorClient
    async def test_mongo():
        client = AsyncIOMotorClient('mongodb://localhost:27017/')
        await client.admin.command('ping')
        print('✅ MongoDB connection successful')
        client.close()
    asyncio.run(test_mongo())
except Exception as e:
    print(f'❌ MongoDB connection failed: {e}')
"
```

---

## 🐍 Python Environment Issues

### 1. Python Version Problems

#### Issue: "Python version not supported"

**Symptoms:**

- Import errors
- Syntax errors
- "Python 3.10+ required" messages

**Solutions:**

```bash
# Check Python version
python --version

# If using Python 3.8 or 3.9, upgrade to 3.10+
# On macOS with Homebrew:
brew install python@3.11

# On Ubuntu/Debian:
sudo apt update
sudo apt install python3.11 python3.11-venv python3.11-pip

# On Windows, download from python.org

# Create new virtual environment with correct Python version
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Issue: "No module named 'job_scraper'"

**Symptoms:**

- ImportError when running scripts
- Module not found errors

**Solutions:**

```bash
# Install in development mode
pip install -e .

# Or add src to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Or run from project root with module syntax
python -m src.main
```

### 2. Virtual Environment Issues

#### Issue: Virtual environment not activated

**Symptoms:**

- Wrong Python interpreter
- Missing packages
- Permission errors

**Solutions:**

```bash
# Check if virtual environment is active
echo $VIRTUAL_ENV

# If not active, activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Verify activation
which python  # Should point to venv/bin/python
pip list      # Should show installed packages
```

#### Issue: Virtual environment corrupted

**Symptoms:**

- Package import errors
- Inconsistent behavior
- Strange errors

**Solutions:**

```bash
# Deactivate current environment
deactivate

# Remove corrupted environment
rm -rf venv

# Create new environment
python -m venv venv
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

---

## 📦 Dependency Issues

### 1. Package Installation Problems

#### Issue: "Failed to install Playwright"

**Symptoms:**

- Playwright installation fails
- Browser download errors
- Permission denied errors

**Solutions:**

```bash
# Reinstall Playwright
pip uninstall playwright
pip install playwright

# Install browsers with force flag
playwright install --force

# If still failing, install system dependencies (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install -y \
    libnss3 \
    libatk-bridge2.0-0 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libasound2

# On macOS
brew install --cask chromium

# On Windows, usually works out of the box
```

#### Issue: "MongoDB driver not found"

**Symptoms:**

- Motor import errors
- Database connection failures

**Solutions:**

```bash
# Install MongoDB driver
pip install motor pymongo

# Verify installation
python -c "import motor; print('Motor installed successfully')"
```

### 2. Version Conflicts

#### Issue: "Incompatible package versions"

**Symptoms:**

- Dependency conflicts
- Import errors
- Runtime errors

**Solutions:**

```bash
# Check for conflicts
pip check

# Update pip
pip install --upgrade pip

# Install with specific versions
pip install "fastapi>=0.100.0" "uvicorn>=0.20.0"

# Use pip-tools for dependency management
pip install pip-tools
pip-compile requirements.in
pip-sync requirements.txt
```

---

## 🗄️ Database Issues

### 1. MongoDB Connection Problems

#### Issue: "MongoDB connection failed"

**Symptoms:**

- Connection timeout errors
- "Connection refused" messages
- Database operations failing

**Solutions:**

```bash
# Check if MongoDB is running
sudo systemctl status mongod

# Start MongoDB if not running
sudo systemctl start mongod

# On macOS with Homebrew
brew services start mongodb/brew/mongodb-community

# On Windows
net start MongoDB

# Test connection
mongosh --eval "db.adminCommand('ping')"

# Check MongoDB logs
sudo tail -f /var/log/mongodb/mongod.log

# Verify connection string
echo $MONGODB_URI
```

#### Issue: "Authentication failed"

**Symptoms:**

- "Authentication failed" errors
- Permission denied messages

**Solutions:**

```bash
# Check if authentication is enabled
grep "auth: true" /etc/mongod.conf

# If authentication is enabled, create user
mongosh
use admin
db.createUser({
  user: "admin",
  pwd: "password",
  roles: ["root"]
})

# Update connection string with credentials
export MONGODB_URI="mongodb://admin:password@localhost:27017/"
```

### 2. Database Performance Issues

#### Issue: "Slow database queries"

**Symptoms:**

- Long response times
- Timeout errors
- High CPU usage

**Solutions:**

```bash
# Check database indexes
mongosh job_scraper --eval "db.jobs.getIndexes()"

# Create missing indexes
mongosh job_scraper --eval "
db.jobs.createIndex({source: 1, scraped_at: -1})
db.jobs.createIndex({company: 1, scraped_at: -1})
db.jobs.createIndex({location: 1, scraped_at: -1})
"

# Check database stats
mongosh job_scraper --eval "db.stats()"

# Check collection stats
mongosh job_scraper --eval "db.jobs.stats()"
```

---

## 🌐 Scraping Issues

### 1. Browser Automation Problems

#### Issue: "Browser not starting"

**Symptoms:**

- Playwright browser launch failures
- "Failed to launch browser" errors
- Browser crashes

**Solutions:**

```bash
# Reinstall Playwright browsers
playwright install --force

# Check system dependencies
playwright install-deps

# Run with visible browser for debugging
export HEADLESS_MODE=false

# Check available browsers
playwright --version
playwright install --help
```

#### Issue: "Page not loading"

**Symptoms:**

- Timeout errors
- Blank pages
- Navigation failures

**Solutions:**

```bash
# Increase timeout
export BROWSER_TIMEOUT=60000

# Check network connectivity
curl -I https://www.naukri.com
curl -I https://www.linkedin.com

# Use different user agent
export BROWSER_USER_AGENT="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# Enable verbose logging
export LOG_LEVEL=DEBUG
```

### 2. Scraping Detection Issues

#### Issue: "Getting blocked by websites"

**Symptoms:**

- CAPTCHA pages
- "Access denied" messages
- No job results

**Solutions:**

```bash
# Increase delays
export SCRAPE_DELAY=2.0
export PAGE_DELAY_MIN=3.0
export PAGE_DELAY_MAX=5.0

# Enable user agent rotation
export ENABLE_USER_AGENT_ROTATION=true

# Use proxy (if available)
export ENABLE_PROXY_SUPPORT=true
export PROXY_LIST="http://proxy1:port,http://proxy2:port"

# Reduce concurrent scrapers
export MAX_CONCURRENT_SCRAPERS=1
```

#### Issue: "CSS selectors not working"

**Symptoms:**

- No jobs extracted
- "Element not found" errors
- Empty results

**Solutions:**

```bash
# Check if website structure changed
# Run with visible browser to inspect
export HEADLESS_MODE=false

# Update selectors in config
# Check config/scraper_config.py

# Enable fallback extraction
export ENABLE_FALLBACK_EXTRACTION=true

# Check browser console for errors
# Look for JavaScript errors or blocked requests
```

---

## 🚀 Performance Issues

### 1. Slow Scraping

#### Issue: "Scraping taking too long"

**Symptoms:**

- Very slow job extraction
- Long delays between pages
- Overall slow performance

**Solutions:**

```bash
# Reduce delays (be careful not to get blocked)
export SCRAPE_DELAY=0.5
export PAGE_DELAY_MIN=1.0
export PAGE_DELAY_MAX=2.0

# Increase concurrent scrapers
export MAX_CONCURRENT_SCRAPERS=4

# Use headless mode
export HEADLESS_MODE=true

# Optimize browser settings
export BROWSER_VIEWPORT_WIDTH=1280
export BROWSER_VIEWPORT_HEIGHT=720

# Disable images and CSS for faster loading
export DISABLE_IMAGES=true
export DISABLE_CSS=true
```

### 2. Memory Issues

#### Issue: "Out of memory errors"

**Symptoms:**

- Memory errors
- Browser crashes
- System slowdown

**Solutions:**

```bash
# Reduce memory usage
export MAX_MEMORY_USAGE_MB=1024
export JOB_BUFFER_SIZE=50

# Limit concurrent scrapers
export MAX_CONCURRENT_SCRAPERS=1

# Enable memory monitoring
export ENABLE_MEMORY_MONITORING=true

# Check system memory
free -h  # Linux
top -l 1 | grep PhysMem  # macOS
```

---

## 🔌 API Issues

### 1. Server Not Starting

#### Issue: "API server won't start"

**Symptoms:**

- Port already in use errors
- Server startup failures
- Connection refused

**Solutions:**

```bash
# Check if port is already in use
lsof -i :8000
netstat -tulpn | grep :8000

# Kill process using the port
sudo kill -9 <PID>

# Use different port
export API_PORT=8001

# Check if MongoDB is accessible
python -c "
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
async def test():
    client = AsyncIOMotorClient('mongodb://localhost:27017/')
    await client.admin.command('ping')
    print('MongoDB OK')
    client.close()
asyncio.run(test())
"
```

#### Issue: "API endpoints not responding"

**Symptoms:**

- 404 errors
- Endpoint not found
- Empty responses

**Solutions:**

```bash
# Check API health
curl http://localhost:8000/health

# Check available endpoints
curl http://localhost:8000/

# Verify API is running
ps aux | grep uvicorn

# Check API logs
tail -f logs/job_scraper.log

# Restart API server
pkill -f uvicorn
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. API Performance Issues

#### Issue: "Slow API responses"

**Symptoms:**

- Long response times
- Timeout errors
- High latency

**Solutions:**

```bash
# Check database performance
mongosh job_scraper --eval "db.jobs.stats()"

# Verify indexes exist
mongosh job_scraper --eval "db.jobs.getIndexes()"

# Check API worker count
export API_WORKERS=4

# Enable caching
export ENABLE_CACHING=true

# Monitor API performance
curl -w "@curl-format.txt" -o /dev/null -s "http://localhost:8000/jobs"
```

---

## 🧪 Testing Issues

### 1. Test Failures

#### Issue: "Tests are failing"

**Symptoms:**

- pytest failures
- Import errors in tests
- Test timeouts

**Solutions:**

```bash
# Install test dependencies
pip install -r requirements-dev.txt

# Run tests with verbose output
pytest -v

# Run specific test file
pytest tests/test_naukri_scraper.py -v

# Run tests with coverage
pytest --cov=src --cov-report=html

# Check test configuration
pytest --collect-only

# Run tests in isolation
pytest -x --tb=short
```

#### Issue: "Test database issues"

**Symptoms:**

- Database connection errors in tests
- Test data conflicts
- Cleanup failures

**Solutions:**

```bash
# Use separate test database
export DATABASE_NAME="job_scraper_test"

# Clean test database before running
mongosh job_scraper_test --eval "db.dropDatabase()"

# Run tests with database setup
pytest --setup-db

# Use test fixtures
pytest --fixtures
```

---

## 📊 Monitoring and Debugging

### 1. Enable Debug Mode

```bash
# Set debug environment
export ENVIRONMENT=development
export LOG_LEVEL=DEBUG
export API_DEBUG=true

# Enable verbose logging
export ENABLE_VERBOSE_LOGGING=true

# Show browser actions
export HEADLESS_MODE=false
export SHOW_BROWSER_ACTIONS=true
```

### 2. Log Analysis

```bash
# View real-time logs
tail -f logs/job_scraper.log

# Filter logs by level
grep "ERROR" logs/job_scraper.log
grep "WARNING" logs/job_scraper.log

# Search for specific errors
grep "Connection failed" logs/job_scraper.log

# Check log file size
ls -lh logs/job_scraper.log
```

### 3. Performance Monitoring

```bash
# Monitor system resources
htop
iotop
nethogs

# Monitor MongoDB
mongosh --eval "db.currentOp()"
mongosh --eval "db.serverStatus()"

# Monitor API performance
curl -w "@curl-format.txt" -o /dev/null -s "http://localhost:8000/health"
```

---

## 🆘 Getting Help

### 1. Self-Diagnosis

```bash
# Run comprehensive health check
python -c "
import asyncio
from src.core.database import DatabaseManager
from src.scrapers.naukri_scraper import NaukriScraper

async def health_check():
    print('=== Health Check ===')

    # Check database
    try:
        db = DatabaseManager()
        await db.connect()
        print('✅ Database: OK')
        await db.disconnect()
    except Exception as e:
        print(f'❌ Database: {e}')

    # Check scraper
    try:
        scraper = NaukriScraper()
        print('✅ Scraper: OK')
    except Exception as e:
        print(f'❌ Scraper: {e}')

asyncio.run(health_check())
"
```

### 2. Collect Debug Information

```bash
# Create debug report
python -c "
import sys
import platform
import subprocess

print('=== Debug Report ===')
print(f'Python: {sys.version}')
print(f'Platform: {platform.platform()}')
print(f'Architecture: {platform.architecture()}')

try:
    result = subprocess.run(['playwright', '--version'],
                          capture_output=True, text=True)
    print(f'Playwright: {result.stdout.strip()}')
except:
    print('Playwright: Not available')

try:
    result = subprocess.run(['mongosh', '--version'],
                          capture_output=True, text=True)
    print(f'MongoDB: {result.stdout.strip()}')
except:
    print('MongoDB: Not available')
"
```

### 3. Common Error Codes

| Error Code     | Meaning             | Solution                             |
| -------------- | ------------------- | ------------------------------------ |
| `EADDRINUSE`   | Port already in use | Change port or kill existing process |
| `ECONNREFUSED` | Connection refused  | Check if service is running          |
| `ETIMEDOUT`    | Connection timeout  | Increase timeout or check network    |
| `ENOMEM`       | Out of memory       | Reduce memory usage or add RAM       |
| `EACCES`       | Permission denied   | Check file permissions               |

---

## 🔗 Related Documentation

- [Installation Guide](../README.md#installation)
- [Configuration Guide](../docs/CONFIGURATION.md)
- [API Reference](../docs/API_REFERENCE.md)
- [Architecture Overview](../ARCHITECTURE.md)

---

## 📞 Support

If you're still experiencing issues after trying these solutions:

1. **Check the logs** for specific error messages
2. **Search existing issues** in the project repository
3. **Create a new issue** with detailed information:
   - Error messages and stack traces
   - System information (OS, Python version, etc.)
   - Steps to reproduce the issue
   - Debug output from the diagnostic commands above

**Remember**: Most issues can be resolved by following the troubleshooting steps above. The key is to isolate the problem and check each component systematically.

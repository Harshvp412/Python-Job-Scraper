# 🏗️ System Architecture

## Overview

The Python Job Scraper is built with a **modular, scalable architecture** that separates concerns and enables easy maintenance and extension. The system follows **asynchronous programming patterns** for high-performance concurrent scraping operations.

## 🏛️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Job Scraping Pipeline                    │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐        │
│  │   Naukri    │    │  LinkedIn   │    │   Future    │        │
│  │   Scraper   │    │   Scraper   │    │  Platforms  │        │
│  └─────────────┘    └─────────────┘    └─────────────┘        │
│         │                   │                   │              │
│         ▼                   ▼                   ▼              │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              Base Scraper Interface                     │    │
│  │  • Browser Management                                  │    │
│  │  • Rate Limiting                                       │    │
│  │  • Error Handling                                      │    │
│  │  • Data Cleaning                                       │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                 │
│                              ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              Pipeline Orchestrator                      │    │
│  │  • Job Coordination                                     │    │
│  │  • Target Management                                    │    │
│  │  • Progress Tracking                                    │    │
│  │  • Error Recovery                                       │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                 │
│                              ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              Data Processing Layer                      │    │
│  │  • Deduplication                                        │    │
│  │  • Validation                                           │    │
│  │  • Transformation                                       │    │
│  │  • Enrichment                                           │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                 │
│                              ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              MongoDB Database                           │    │
│  │  • Jobs Collection                                     │    │
│  │  • Companies Collection                                │    │
│  │  • Tags Collection                                     │    │
│  │  • Statistics Collection                               │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              │                                 │
│                              ▼                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              API Layer (FastAPI)                       │    │
│  │  • REST Endpoints                                       │    │
│  │  • Query Processing                                     │    │
│  │  • Response Formatting                                  │    │
│  │  • Rate Limiting                                        │    │
│  └─────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow Architecture

### 1. Scraping Flow

```mermaid
graph TD
    A[Pipeline Start] --> B[Initialize Scrapers]
    B --> C[Setup Browser Instances]
    C --> D[Select Target Platform]

    D --> E{Platform Type}
    E -->|Naukri| F[Naukri Scraper]
    E -->|LinkedIn| G[LinkedIn Scraper]

    F --> H[Department-based Scraping]
    F --> I[Location-based Scraping]
    F --> J[Experience-based Scraping]
    F --> K[Company Type Scraping]

    G --> L[Keyword-based Scraping]
    G --> M[Category-based Scraping]
    G --> N[Location-based Scraping]

    H --> O[Extract Jobs from Page]
    I --> O
    J --> O
    K --> O
    L --> O
    M --> O
    N --> O

    O --> P{Jobs Found?}
    P -->|Yes| Q[Process Job Data]
    P -->|No| R[Try Fallback Methods]

    R --> S[Generic Selectors]
    S --> T[Text-based Extraction]

    Q --> U[Clean & Validate Data]
    T --> U

    U --> V[Store in Memory Buffer]
    V --> W{Target Reached?}

    W -->|No| X[Next Page/Search]
    W -->|Yes| Y[Move to Next Strategy]

    X --> O
    Y --> Z[Next Platform/Strategy]
    Z --> D

    W -->|All Done| AA[Pipeline Complete]
```

### 2. Data Processing Flow

```mermaid
graph TD
    A[Raw Job Data] --> B[Data Validation]
    B --> C{Valid Data?}

    C -->|No| D[Log Error & Skip]
    C -->|Yes| E[Data Cleaning]

    E --> F[Text Normalization]
    E --> G[URL Validation]
    E --> H[Salary Parsing]
    E --> I[Location Standardization]

    F --> J[Data Enrichment]
    G --> J
    H --> J
    I --> J

    J --> K[Tag Extraction]
    J --> L[Remote Job Detection]
    J --> M[Company Normalization]

    K --> N[Deduplication Check]
    L --> N
    M --> N

    N --> O{Duplicate Found?}
    O -->|Yes| P[Skip & Log]
    O -->|No| Q[Prepare for Storage]

    Q --> R[Database Insert]
    R --> S[Update Statistics]
    S --> T[Success Log]
```

### 3. API Request Flow

```mermaid
graph TD
    A[Client Request] --> B[FastAPI Router]
    B --> C[Authentication/Validation]
    C --> D[Rate Limiting Check]

    D --> E{Rate Limit Exceeded?}
    E -->|Yes| F[Return 429 Error]
    E -->|No| G[Parse Query Parameters]

    G --> H[Build Database Query]
    H --> I[Execute MongoDB Query]

    I --> J{Query Success?}
    J -->|No| K[Return 500 Error]
    J -->|Yes| L[Process Results]

    L --> M[Apply Pagination]
    L --> N[Format Response]
    L --> O[Add Metadata]

    M --> P[Return Response]
    N --> P
    O --> P

    P --> Q[Log Request]
    Q --> R[Update Metrics]
```

## 🧩 Component Architecture

### 1. Base Scraper Class

```python
class BaseScraper(ABC):
    """
    Abstract base class providing common scraping functionality
    """

    def __init__(self, platform_name: str):
        self.platform_name = platform_name
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None

    @abstractmethod
    async def scrape_jobs(self, target_count: int) -> List[Dict[str, Any]]:
        """Abstract method for job scraping implementation"""
        pass

    async def setup_browser(self, headless: bool = True):
        """Setup browser with anti-detection measures"""
        pass

    async def cleanup(self):
        """Clean up browser resources"""
        pass

    async def safe_sleep(self, min_seconds: float, max_seconds: float):
        """Randomized sleep to avoid detection"""
        pass
```

### 2. Scraper Implementation Pattern

```python
class NaukriScraper(BaseScraper):
    """
    Naukri-specific scraper implementation
    """

    def __init__(self):
        super().__init__("Naukri")
        self.departments = ["IT", "Sales", "Marketing", ...]
        self.locations = ["Mumbai", "Delhi", "Bangalore", ...]
        self.experience_levels = ["Fresher", "1-3 years", ...]
        self.company_types = ["Startup", "MNC", "Product", ...]

    async def scrape_jobs(self, target_count: int) -> List[Dict[str, Any]]:
        """Multi-strategy scraping approach"""
        all_jobs = []

        # Strategy 1: Department-based
        for dept in self.departments:
            if len(all_jobs) >= target_count:
                break
            jobs = await self._scrape_department(dept, target_count - len(all_jobs))
            all_jobs.extend(jobs)

        # Strategy 2: Location-based (if needed)
        if len(all_jobs) < target_count:
            # Continue with other strategies...
            pass

        return self._remove_duplicates(all_jobs)
```

### 3. Pipeline Orchestrator

```python
class JobScrapingPipeline:
    """
    Main pipeline orchestrator
    """

    def __init__(self):
        self.naukri_scraper = NaukriScraper()
        self.linkedin_scraper = LinkedInScraper()
        self.db_manager = DatabaseManager()

    async def run_pipeline(self, target_jobs_per_platform: int = 1000):
        """Execute complete scraping pipeline"""

        # Phase 1: Naukri Scraping
        naukri_jobs = await self.naukri_scraper.scrape_jobs(target_jobs_per_platform)

        # Phase 2: LinkedIn Scraping
        linkedin_jobs = await self.linkedin_scraper.scrape_jobs(target_jobs_per_platform)

        # Phase 3: Data Processing
        all_jobs = naukri_jobs + linkedin_jobs
        processed_jobs = self._process_jobs(all_jobs)

        # Phase 4: Database Storage
        saved_count = await self.db_manager.save_jobs(processed_jobs)

        return {
            'naukri_jobs': len(naukri_jobs),
            'linkedin_jobs': len(linkedin_jobs),
            'total_scraped': len(all_jobs),
            'saved_to_db': saved_count
        }
```

## 🗄️ Database Architecture

### 1. Collections Structure

```mermaid
erDiagram
    JOBS {
        ObjectId _id
        String title
        String company
        String location
        String salary
        Array skills
        String job_url
        String source
        Date posted_date
        Date scraped_at
        Boolean is_remote
        Number salary_min
        Number salary_max
        String salary_currency
        Array tags
    }

    COMPANIES {
        ObjectId _id
        String name
        String normalized_name
        String industry
        String size
        String location
        Date first_seen
        Date last_updated
        Number job_count
    }

    LOCATIONS {
        ObjectId _id
        String name
        String normalized_name
        String country
        String state
        String city
        Number job_count
        Date last_updated
    }

    TAGS {
        ObjectId _id
        String name
        String category
        Number frequency
        Date first_seen
        Date last_updated
    }

    STATISTICS {
        ObjectId _id
        String source
        Date date
        Number jobs_scraped
        Number jobs_saved
        Number errors
        Number duplicates
        Object performance_metrics
    }

    JOBS ||--o{ COMPANIES : "belongs_to"
    JOBS ||--o{ LOCATIONS : "located_in"
    JOBS ||--o{ TAGS : "has_tags"
    JOBS ||--o{ STATISTICS : "tracked_in"
```

### 2. Indexing Strategy

```javascript
// Primary Indexes
db.jobs.createIndex({ source: 1, scraped_at: -1 });
db.jobs.createIndex({ company: 1, scraped_at: -1 });
db.jobs.createIndex({ location: 1, scraped_at: -1 });
db.jobs.createIndex({ tags: 1, scraped_at: -1 });

// Search Indexes
db.jobs.createIndex({ title: "text", description: "text" });
db.jobs.createIndex({ salary_min: 1, salary_max: 1 });

// Deduplication Indexes
db.jobs.createIndex({ job_url: 1 }, { unique: true });
db.jobs.createIndex({ title: 1, company: 1, location: 1 });

// Performance Indexes
db.jobs.createIndex({ scraped_at: -1 });
db.jobs.createIndex({ posted_date: -1 });
```

## 🔧 Configuration Architecture

### 1. Environment Configuration

```python
# config/settings.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    mongodb_uri: str = "mongodb://localhost:27017/"
    database_name: str = "job_scraper"

    # Scraping
    headless_mode: bool = True
    scrape_delay: float = 1.0
    max_retries: int = 3
    max_concurrent_scrapers: int = 2

    # Rate Limiting
    requests_per_second: float = 1.0
    rate_limit_enabled: bool = True

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug_mode: bool = False

    class Config:
        env_file = ".env"
        case_sensitive = False
```

### 2. Scraper Configuration

```python
# config/scraper_config.py
SCRAPER_CONFIGS = {
    "naukri": {
        "base_url": "https://www.naukri.com",
        "search_patterns": [
            "https://www.naukri.com/{department}-jobs",
            "https://www.naukri.com/jobs-in-{location}",
            "https://www.naukri.com/{experience}-jobs"
        ],
        "selectors": {
            "job_container": ".srp-jobtuple-wrapper",
            "title": ".jobTuple__title",
            "company": ".jobTuple__company",
            "location": ".jobTuple__location",
            "experience": ".jobTuple__experience",
            "salary": ".jobTuple__salary"
        },
        "fallback_selectors": [
            "div[class*='job']",
            "div[class*='listing']",
            "div[class*='result']"
        ],
        "rate_limits": {
            "requests_per_second": 1.0,
            "page_delay": (2, 3),
            "max_pages_per_search": 20
        }
    },
    "linkedin": {
        "base_url": "https://www.linkedin.com/jobs",
        "search_patterns": [
            "https://www.linkedin.com/jobs/search/?keywords={keyword}",
            "https://www.linkedin.com/jobs/search/?location={location}",
            "https://www.linkedin.com/jobs/search/?f_E={experience}"
        ],
        "selectors": {
            "job_container": ".job-search-card",
            "title": ".job-search-card__title",
            "company": ".job-search-card__subtitle",
            "location": ".job-search-card__location",
            "posted_time": ".job-search-card__listdate"
        },
        "rate_limits": {
            "requests_per_second": 1.0,
            "scroll_delay": (1, 2),
            "max_scrolls_per_search": 50
        }
    }
}
```

## 🚀 Performance Architecture

### 1. Concurrency Model

```python
async def run_concurrent_scraping():
    """Run multiple scrapers concurrently"""

    # Create tasks for each platform
    tasks = [
        asyncio.create_task(scrape_naukri(target_count=1000)),
        asyncio.create_task(scrape_linkedin(target_count=1000))
    ]

    # Execute concurrently
    results = await asyncio.gather(*tasks, return_exceptions=True)

    # Process results
    for i, result in enumerate(results):
        if isinstance(result, Exception):
            logger.error(f"Scraper {i} failed: {result}")
        else:
            logger.info(f"Scraper {i} completed: {len(result)} jobs")

    return results
```

### 2. Memory Management

```python
class MemoryManager:
    """Manages memory usage during scraping"""

    def __init__(self, max_memory_mb: int = 2048):
        self.max_memory_mb = max_memory_mb
        self.job_buffer = []
        self.buffer_size = 100

    async def add_job(self, job: Dict[str, Any]):
        """Add job to buffer with memory management"""
        self.job_buffer.append(job)

        # Check memory usage
        if len(self.job_buffer) >= self.buffer_size:
            await self.flush_buffer()

        # Check if memory limit exceeded
        if self.get_memory_usage() > self.max_memory_mb:
            await self.emergency_flush()

    async def flush_buffer(self):
        """Flush jobs to database"""
        if self.job_buffer:
            await self.db_manager.save_jobs(self.job_buffer)
            self.job_buffer.clear()
```

## 🛡️ Security & Compliance Architecture

### 1. Rate Limiting Implementation

```python
class RateLimiter:
    """Implements rate limiting for scraping operations"""

    def __init__(self, requests_per_second: float = 1.0):
        self.requests_per_second = requests_per_second
        self.min_interval = 1.0 / requests_per_second
        self.last_request_time = 0

    async def wait_if_needed(self):
        """Wait if necessary to respect rate limits"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time

        if time_since_last < self.min_interval:
            wait_time = self.min_interval - time_since_last
            await asyncio.sleep(wait_time)

        self.last_request_time = time.time()
```

### 2. Anti-Detection Measures

```python
class AntiDetectionManager:
    """Manages anti-detection measures"""

    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
        ]
        self.current_user_agent = random.choice(self.user_agents)

    async def setup_stealth_browser(self, page: Page):
        """Setup browser with stealth measures"""
        await page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
            });
        """)

        await page.set_extra_http_headers({
            'User-Agent': self.current_user_agent,
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br'
        })
```

## 📊 Monitoring & Observability

### 1. Metrics Collection

```python
class MetricsCollector:
    """Collects and reports scraping metrics"""

    def __init__(self):
        self.metrics = {
            'jobs_scraped': 0,
            'jobs_saved': 0,
            'errors': 0,
            'start_time': time.time(),
            'platform_metrics': {}
        }

    def record_job_scraped(self, platform: str):
        """Record a job being scraped"""
        self.metrics['jobs_scraped'] += 1
        if platform not in self.metrics['platform_metrics']:
            self.metrics['platform_metrics'][platform] = {'scraped': 0, 'saved': 0}
        self.metrics['platform_metrics'][platform]['scraped'] += 1

    def get_performance_report(self) -> Dict[str, Any]:
        """Generate performance report"""
        elapsed_time = time.time() - self.metrics['start_time']
        jobs_per_second = self.metrics['jobs_scraped'] / elapsed_time

        return {
            'total_jobs_scraped': self.metrics['jobs_scraped'],
            'total_jobs_saved': self.metrics['jobs_saved'],
            'error_rate': self.metrics['errors'] / max(self.metrics['jobs_scraped'], 1),
            'jobs_per_second': jobs_per_second,
            'elapsed_time_seconds': elapsed_time,
            'platform_breakdown': self.metrics['platform_metrics']
        }
```

### 2. Health Checks

```python
class HealthChecker:
    """Performs system health checks"""

    async def check_system_health(self) -> Dict[str, Any]:
        """Check overall system health"""
        health_status = {
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'checks': {}
        }

        # Check MongoDB connection
        try:
            await self.db_manager.ping()
            health_status['checks']['database'] = {'status': 'healthy'}
        except Exception as e:
            health_status['checks']['database'] = {'status': 'unhealthy', 'error': str(e)}
            health_status['status'] = 'unhealthy'

        # Check scraper availability
        try:
            await self.test_scrapers()
            health_status['checks']['scrapers'] = {'status': 'healthy'}
        except Exception as e:
            health_status['checks']['scrapers'] = {'status': 'unhealthy', 'error': str(e)}
            health_status['status'] = 'unhealthy'

        return health_status
```

## 🔄 Deployment Architecture

### 1. Docker Architecture

```dockerfile
# Multi-stage build for production
FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim as runtime
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list' \
    && apt-get update \
    && apt-get install -y google-chrome-stable fonts-ipafont-gothic fonts-wqy-zenhei fonts-thai-tlwg fonts-kacst fonts-freefont-ttf libxss1 \
    --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy Python packages
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy application code
COPY src/ ./src/
COPY config/ ./config/

# Install Playwright browsers
RUN playwright install chromium

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run application
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 2. Kubernetes Architecture

```yaml
# k8s/job-scraper-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: job-scraper
  labels:
    app: job-scraper
spec:
  replicas: 3
  selector:
    matchLabels:
      app: job-scraper
  template:
    metadata:
      labels:
        app: job-scraper
    spec:
      containers:
        - name: job-scraper
          image: job-scraper:latest
          ports:
            - containerPort: 8000
          env:
            - name: MONGODB_URI
              valueFrom:
                secretKeyRef:
                  name: mongodb-secret
                  key: uri
            - name: DATABASE_NAME
              value: "job_scraper"
          resources:
            requests:
              memory: "1Gi"
              cpu: "500m"
            limits:
              memory: "2Gi"
              cpu: "1000m"
          livenessProbe:
            httpGet:
              path: /health
              port: 8000
            initialDelaySeconds: 30
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /health
              port: 8000
            initialDelaySeconds: 5
            periodSeconds: 5
```

## 🔮 Future Architecture Considerations

### 1. Scalability Improvements

- **Microservices Architecture**: Split into separate services for scraping, processing, and API
- **Message Queues**: Use Redis/RabbitMQ for job distribution
- **Horizontal Scaling**: Support for multiple scraper instances
- **Load Balancing**: Distribute scraping load across multiple servers

### 2. Advanced Features

- **Machine Learning**: AI-powered job classification and matching
- **Real-time Updates**: WebSocket support for live job updates
- **Advanced Analytics**: Job market trends and insights
- **Multi-language Support**: International job market coverage

### 3. Performance Optimizations

- **Caching Layer**: Redis cache for frequently accessed data
- **Database Sharding**: Distribute data across multiple MongoDB instances
- **CDN Integration**: Fast content delivery for API responses
- **Async Processing**: Background job processing with Celery

---

**This architecture provides a solid foundation for a production-ready job scraping system that is scalable, maintainable, and compliant with web scraping best practices.**

# 🌐 API Reference

## Overview

The Job Scraper API provides RESTful endpoints for accessing job data, managing scraping operations, and monitoring system health. Built with FastAPI, it offers automatic documentation, validation, and high performance.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API operates without authentication. In production environments, consider implementing:

- API key authentication
- JWT tokens
- OAuth 2.0

## Response Format

All API responses follow this standard format:

```json
{
  "success": true,
  "data": {...},
  "message": "Operation completed successfully",
  "timestamp": "2024-01-15T12:00:00Z",
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 1000,
    "pages": 50
  }
}
```

## Error Responses

Error responses follow this format:

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": {...}
  },
  "timestamp": "2024-01-15T12:00:00Z"
}
```

## Common HTTP Status Codes

- **200**: Success
- **201**: Created
- **400**: Bad Request
- **401**: Unauthorized
- **404**: Not Found
- **422**: Validation Error
- **429**: Too Many Requests
- **500**: Internal Server Error

---

## 🔍 Core Endpoints

### 1. Root Endpoint

#### `GET /`

Returns API information and available endpoints.

**Response:**

```json
{
  "success": true,
  "data": {
    "name": "Job Scraper API",
    "version": "1.0.0",
    "description": "Comprehensive job scraping and aggregation API",
    "endpoints": {
      "jobs": "/jobs",
      "companies": "/companies",
      "locations": "/locations",
      "tags": "/tags",
      "search": "/search",
      "stats": "/stats",
      "health": "/health"
    }
  }
}
```

---

### 2. Health Check

#### `GET /health`

Returns system health status.

**Response:**

```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "timestamp": "2024-01-15T12:00:00Z",
    "checks": {
      "database": {
        "status": "healthy",
        "response_time_ms": 45
      },
      "scrapers": {
        "status": "healthy",
        "naukri": "available",
        "linkedin": "available"
      },
      "api": {
        "status": "healthy",
        "uptime_seconds": 3600
      }
    }
  }
}
```

---

### 3. Jobs Endpoints

#### `GET /jobs`

Retrieve jobs with filtering, sorting, and pagination.

**Query Parameters:**

- `page` (int, optional): Page number (default: 1)
- `per_page` (int, optional): Items per page (default: 20, max: 100)
- `source` (string, optional): Filter by source (naukri, linkedin)
- `company` (string, optional): Filter by company name
- `location` (string, optional): Filter by location
- `remote` (boolean, optional): Filter by remote status
- `salary_min` (int, optional): Minimum salary
- `salary_max` (int, optional): Maximum salary
- `tags` (string, optional): Comma-separated tags
- `posted_after` (string, optional): ISO date string
- `posted_before` (string, optional): ISO date string
- `sort_by` (string, optional): Sort field (posted_date, salary_min, company)
- `sort_order` (string, optional): Sort order (asc, desc)

**Example Request:**

```
GET /jobs?source=naukri&remote=true&per_page=50&sort_by=posted_date&sort_order=desc
```

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "507f1f77bcf86cd799439011",
      "title": "Senior Python Developer",
      "company": "Tech Corp",
      "location": "Mumbai, Maharashtra",
      "salary": "$80,000 - $120,000 per year",
      "salary_min": 80000,
      "salary_max": 120000,
      "salary_currency": "USD",
      "tags": ["python", "django", "aws", "postgresql"],
      "is_remote": false,
      "posted_date": "2024-01-15T10:00:00Z",
      "job_url": "https://example.com/job/123",
      "source": "naukri",
      "scraped_at": "2024-01-15T12:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 50,
    "total": 1250,
    "pages": 25
  }
}
```

#### `GET /jobs/{job_id}`

Retrieve a specific job by ID.

**Path Parameters:**

- `job_id` (string): Job ID

**Response:**

```json
{
  "success": true,
  "data": {
    "id": "507f1f77bcf86cd799439011",
    "title": "Senior Python Developer",
    "company": "Tech Corp",
    "location": "Mumbai, Maharashtra",
    "salary": "$80,000 - $120,000 per year",
    "salary_min": 80000,
    "salary_max": 120000,
    "salary_currency": "USD",
    "description": "We are looking for a Senior Python Developer...",
    "requirements": [
      "5+ years Python experience",
      "Django framework",
      "AWS knowledge"
    ],
    "tags": ["python", "django", "aws", "postgresql"],
    "is_remote": false,
    "posted_date": "2024-01-15T10:00:00Z",
    "job_url": "https://example.com/job/123",
    "source": "naukri",
    "scraped_at": "2024-01-15T12:00:00Z",
    "updated_at": "2024-01-15T12:00:00Z"
  }
}
```

---

### 4. Search Endpoint

#### `GET /search`

Search jobs across all fields using text search.

**Query Parameters:**

- `q` (string, required): Search query
- `page` (int, optional): Page number (default: 1)
- `per_page` (int, optional): Items per page (default: 20, max: 100)
- `source` (string, optional): Filter by source
- `sort_by` (string, optional): Sort field
- `sort_order` (string, optional): Sort order

**Example Request:**

```
GET /search?q=python developer remote&source=linkedin&per_page=30
```

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "507f1f77bcf86cd799439011",
      "title": "Python Developer (Remote)",
      "company": "Remote Tech",
      "location": "Remote",
      "tags": ["python", "remote", "developer"],
      "is_remote": true,
      "source": "linkedin",
      "relevance_score": 0.95
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 30,
    "total": 150,
    "pages": 5
  }
}
```

---

### 5. Companies Endpoint

#### `GET /companies`

Retrieve unique companies with job counts.

**Query Parameters:**

- `page` (int, optional): Page number (default: 1)
- `per_page` (int, optional): Items per page (default: 20, max: 100)
- `industry` (string, optional): Filter by industry
- `sort_by` (string, optional): Sort field (name, job_count, last_updated)
- `sort_order` (string, optional): Sort order (asc, desc)

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "507f1f77bcf86cd799439012",
      "name": "Tech Corp",
      "normalized_name": "tech corp",
      "industry": "Technology",
      "size": "500-1000",
      "location": "Mumbai, Maharashtra",
      "job_count": 25,
      "first_seen": "2024-01-01T00:00:00Z",
      "last_updated": "2024-01-15T12:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 150,
    "pages": 8
  }
}
```

---

### 6. Locations Endpoint

#### `GET /locations`

Retrieve unique locations with job counts.

**Query Parameters:**

- `page` (int, optional): Page number (default: 1)
- `per_page` (int, optional): Items per page (default: 20, max: 100)
- `country` (string, optional): Filter by country
- `sort_by` (string, optional): Sort field (name, job_count, last_updated)
- `sort_order` (string, optional): Sort order (asc, desc)

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "507f1f77bcf86cd799439013",
      "name": "Mumbai, Maharashtra",
      "normalized_name": "mumbai maharashtra",
      "country": "India",
      "state": "Maharashtra",
      "city": "Mumbai",
      "job_count": 150,
      "last_updated": "2024-01-15T12:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 75,
    "pages": 4
  }
}
```

---

### 7. Tags Endpoint

#### `GET /tags`

Retrieve unique tags with frequency counts.

**Query Parameters:**

- `page` (int, optional): Page number (default: 1)
- `per_page` (int, optional): Items per page (default: 20, max: 100)
- `category` (string, optional): Filter by category
- `sort_by` (string, optional): Sort field (name, frequency, last_updated)
- `sort_order` (string, optional): Sort order (asc, desc)

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "id": "507f1f77bcf86cd799439014",
      "name": "python",
      "category": "programming",
      "frequency": 250,
      "first_seen": "2024-01-01T00:00:00Z",
      "last_updated": "2024-01-15T12:00:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 200,
    "pages": 10
  }
}
```

---

### 8. Statistics Endpoint

#### `GET /stats`

Retrieve scraping and system statistics.

**Query Parameters:**

- `source` (string, optional): Filter by source
- `days` (int, optional): Number of days to look back (default: 30)
- `group_by` (string, optional): Group by (day, week, month)

**Response:**

```json
{
  "success": true,
  "data": {
    "overview": {
      "total_jobs": 2500,
      "total_companies": 150,
      "total_locations": 75,
      "total_tags": 200
    },
    "by_source": {
      "naukri": {
        "total_jobs": 1200,
        "jobs_today": 25,
        "jobs_this_week": 150,
        "jobs_this_month": 600
      },
      "linkedin": {
        "total_jobs": 1300,
        "jobs_today": 30,
        "jobs_this_week": 180,
        "jobs_this_month": 700
      }
    },
    "by_location": {
      "Mumbai": 300,
      "Delhi": 250,
      "Bangalore": 200,
      "Remote": 150
    },
    "by_company_type": {
      "Startup": 400,
      "MNC": 600,
      "Product": 800,
      "Service": 700
    },
    "performance": {
      "scraping_success_rate": 0.95,
      "average_scraping_time_seconds": 45,
      "last_scraping_run": "2024-01-15T10:00:00Z"
    }
  }
}
```

---

## 🔧 Management Endpoints

### 1. Scraping Control

#### `POST /admin/scrape/start`

Start a new scraping job.

**Request Body:**

```json
{
  "platforms": ["naukri", "linkedin"],
  "target_jobs_per_platform": 1000,
  "headless": true,
  "delay": 1.0
}
```

**Response:**

```json
{
  "success": true,
  "data": {
    "job_id": "scrape_12345",
    "status": "started",
    "platforms": ["naukri", "linkedin"],
    "target_jobs": 1000,
    "estimated_duration_minutes": 45
  }
}
```

#### `GET /admin/scrape/status/{job_id}`

Get scraping job status.

**Response:**

```json
{
  "success": true,
  "data": {
    "job_id": "scrape_12345",
    "status": "running",
    "progress": {
      "naukri": {
        "jobs_scraped": 450,
        "pages_processed": 15,
        "current_strategy": "department-based"
      },
      "linkedin": {
        "jobs_scraped": 380,
        "scrolls_processed": 25,
        "current_strategy": "keyword-based"
      }
    },
    "started_at": "2024-01-15T10:00:00Z",
    "estimated_completion": "2024-01-15T10:45:00Z"
  }
}
```

#### `POST /admin/scrape/stop/{job_id}`

Stop a running scraping job.

**Response:**

```json
{
  "success": true,
  "data": {
    "job_id": "scrape_12345",
    "status": "stopped",
    "total_jobs_scraped": 830,
    "stopped_at": "2024-01-15T10:30:00Z"
  }
}
```

---

### 2. System Management

#### `POST /admin/system/restart`

Restart the scraping system.

**Response:**

```json
{
  "success": true,
  "data": {
    "message": "System restart initiated",
    "restart_time": "2024-01-15T12:00:00Z"
  }
}
```

#### `GET /admin/system/logs`

Get system logs.

**Query Parameters:**

- `level` (string, optional): Log level (DEBUG, INFO, WARNING, ERROR)
- `source` (string, optional): Log source
- `limit` (int, optional): Number of log entries (default: 100)
- `since` (string, optional): ISO timestamp

**Response:**

```json
{
  "success": true,
  "data": [
    {
      "timestamp": "2024-01-15T12:00:00Z",
      "level": "INFO",
      "source": "naukri_scraper",
      "message": "Successfully scraped 25 jobs from IT department"
    }
  ]
}
```

---

## 📊 Rate Limiting

The API implements rate limiting to ensure fair usage:

- **General endpoints**: 100 requests per minute
- **Search endpoints**: 50 requests per minute
- **Admin endpoints**: 10 requests per minute

Rate limit headers are included in responses:

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642248000
```

---

## 🔍 Filtering and Sorting

### Filtering

Most endpoints support filtering by common fields:

- **Text fields**: Partial matching (case-insensitive)
- **Numeric fields**: Range queries (e.g., `salary_min=50000&salary_max=100000`)
- **Date fields**: ISO 8601 format
- **Boolean fields**: `true`/`false` or `1`/`0`

### Sorting

Supported sort fields vary by endpoint:

- **Jobs**: `posted_date`, `salary_min`, `company`, `location`, `scraped_at`
- **Companies**: `name`, `job_count`, `last_updated`
- **Locations**: `name`, `job_count`, `last_updated`
- **Tags**: `name`, `frequency`, `last_updated`

Sort order: `asc` (ascending) or `desc` (descending)

---

## 📝 Examples

### Complete Job Search Example

```bash
curl -X GET "http://localhost:8000/jobs" \
  -H "Accept: application/json" \
  -G \
  -d "source=naukri" \
  -d "remote=true" \
  -d "salary_min=50000" \
  -d "salary_max=150000" \
  -d "tags=python,django" \
  -d "posted_after=2024-01-01" \
  -d "per_page=50" \
  -d "sort_by=posted_date" \
  -d "sort_order=desc"
```

### Search Jobs by Text

```bash
curl -X GET "http://localhost:8000/search" \
  -H "Accept: application/json" \
  -G \
  -d "q=python developer remote" \
  -d "source=linkedin" \
  -d "per_page=30"
```

### Get Company Statistics

```bash
curl -X GET "http://localhost:8000/stats" \
  -H "Accept: application/json" \
  -G \
  -d "source=naukri" \
  -d "days=7"
```

---

## 🚀 Performance Tips

1. **Use pagination**: Always specify `per_page` to limit response size
2. **Filter early**: Apply filters to reduce data transfer
3. **Cache responses**: Implement client-side caching for static data
4. **Batch requests**: Use multiple queries instead of large result sets
5. **Monitor rate limits**: Respect API rate limits to avoid throttling

---

## 🔗 Related Documentation

- [Installation Guide](../README.md#installation)
- [Architecture Overview](../ARCHITECTURE.md)
- [Configuration Guide](../docs/CONFIGURATION.md)
- [Troubleshooting](../docs/TROUBLESHOOTING.md)

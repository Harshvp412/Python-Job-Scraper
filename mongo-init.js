// MongoDB initialization script
// This script runs when the MongoDB container starts for the first time

// Create the job_scraper database
db = db.getSiblingDB("job_scraper");

// Create collections
db.createCollection("jobs");
db.createCollection("job_tags");

// Create indexes for better performance
db.jobs.createIndex({ job_url: 1 }, { unique: true });
db.jobs.createIndex({ source: 1 });
db.jobs.createIndex({ company: 1 });
db.jobs.createIndex({ location: 1 });
db.jobs.createIndex({ is_remote: 1 });
db.jobs.createIndex({ posted_date: -1 });
db.jobs.createIndex({ scraped_at: -1 });
db.jobs.createIndex({ tags: 1 });
db.jobs.createIndex({ salary_min: 1 });
db.jobs.createIndex({ salary_max: 1 });

db.job_tags.createIndex({ name: 1 }, { unique: true });
db.job_tags.createIndex({ category: 1 });

print("Job Scraper database initialized successfully!");
print("Collections created: jobs, job_tags");
print("Indexes created for optimal performance");

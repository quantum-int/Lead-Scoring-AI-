# 🔌 Lead Scoring AI - API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently using open endpoints for demo purposes. For production use:
- JWT tokens
- API keys
- Rate limiting

## Endpoints

### 1. Health Check
**GET** `/health`

Check if the API server is running and models are loaded.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-09-30T15:30:00.000Z",
  "models_loaded": true
}
```

### 2. Score Lead
**POST** `/score-lead`

Score a single lead using AI models.

**Request Body:**
```json
{
  "lead_id": "LEAD_000001",
  "company_name": "TechCorp Inc",
  "industry": "Technology",
  "company_size": "201-500",
  "country": "United States",
  "job_title": "VP Marketing",
  "seniority_level": "VP",
  "lead_source": "LinkedIn",
  "created_date": "2025-09-15",
  "last_activity_date": "2025-09-28",
  "website_visits": 15,
  "page_views": 45,
  "time_on_site_seconds": 1200,
  "content_downloads": 3,
  "email_opens": 8,
  "email_clicks": 5,
  "social_engagement_score": 12,
  "budget_range": "$100K-$500K",
  "is_decision_maker": true
}
```

**Response:**
```json
{
  "lead_id": "LEAD_000001",
  "lead_score": 85,
  "lead_grade": "A",
  "conversion_probability": 78.5,
  "model_predictions": {
    "random_forest": 79.2,
    "gradient_boosting": 76.8,
    "logistic_regression": 79.5,
    "ensemble": 78.5
  },
  "recommendation": "High priority - Contact immediately for demo/sales call",
  "timestamp": "2025-09-30T15:30:00.000Z"
}
```

### 3. Get Leads
**GET** `/leads`

Retrieve leads with optional filtering.

**Query Parameters:**
- `grade` (string): Filter by lead grade (A, B, C, D)
- `limit` (integer): Number of results (default: 100)
- `offset` (integer): Pagination offset (default: 0)

**Response:**
```json
{
  "leads": [
    {
      "id": 1,
      "lead_id": "LEAD_000001",
      "company_name": "TechCorp Inc",
      "industry": "Technology",
      "lead_score": 85,
      "lead_grade": "A",
      "conversion_probability": 78.5,
      "created_at": "2025-09-30T15:30:00.000Z"
    }
  ],
  "total_count": 2500,
  "limit": 100,
  "offset": 0
}
```

### 4. Analytics
**GET** `/analytics`

Get analytics and insights data.

**Response:**
```json
{
  "grade_distribution": [
    {"lead_grade": "A", "count": 1636},
    {"lead_grade": "B", "count": 745},
    {"lead_grade": "C", "count": 116},
    {"lead_grade": "D", "count": 3}
  ],
  "probability_stats": {
    "avg_prob": 65.2,
    "min_prob": 5.1,
    "max_prob": 95.0
  },
  "source_performance": [
    {
      "lead_source": "Referral",
      "lead_count": 248,
      "avg_prob": 75.2,
      "avg_score": 82.1
    }
  ],
  "industry_performance": [
    {
      "industry": "Technology",
      "lead_count": 252,
      "avg_prob": 68.9,
      "avg_score": 84.2
    }
  ],
  "model_metrics": {
    "random_forest": {
      "accuracy": 0.7680,
      "precision": 0.7896,
      "recall": 0.9252,
      "f1_score": 0.8520,
      "auc_roc": 0.7424
    }
  },
  "timestamp": "2025-09-30T15:30:00.000Z"
}
```

### 5. Batch Score
**POST** `/batch-score`

Score multiple leads in a single request.

**Request Body:**
```json
{
  "leads": [
    {
      "lead_id": "LEAD_000001",
      "industry": "Technology",
      // ... other lead data
    },
    {
      "lead_id": "LEAD_000002",
      "industry": "Healthcare",
      // ... other lead data
    }
  ]
}
```

**Response:**
```json
{
  "results": [
    {
      "lead_id": "LEAD_000001",
      "lead_score": 85,
      "lead_grade": "A",
      "conversion_probability": 78.5,
      "status": "success"
    },
    {
      "lead_id": "LEAD_000002",
      "lead_score": 64,
      "lead_grade": "B",
      "conversion_probability": 45.2,
      "status": "success"
    }
  ],
  "total_processed": 2,
  "successful": 2,
  "failed": 0,
  "timestamp": "2025-09-30T15:30:00.000Z"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing required field: lead_id"
}
```

### 500 Internal Server Error
```json
{
  "error": "Error preparing features for prediction"
}
```

## Data Types

### Lead Grades
- **A**: Score 80-100 (Excellent prospects)
- **B**: Score 60-79 (Good prospects)
- **C**: Score 40-59 (Average prospects)
- **D**: Score 0-39 (Poor prospects)

### Industries
- Technology
- Healthcare
- Financial Services
- Manufacturing
- Retail
- Education
- Real Estate
- Legal Services
- Marketing
- Consulting

### Company Sizes
- 1-10
- 11-50
- 51-200
- 201-500
- 501-1000
- 1000+

### Budget Ranges
- <$10K
- $10K-$50K
- $50K-$100K
- $100K-$500K
- $500K+

### Lead Sources
- Website
- LinkedIn
- Google Ads
- Facebook Ads
- Referral
- Email Campaign
- Webinar
- Trade Show
- Content Download
- Demo Request

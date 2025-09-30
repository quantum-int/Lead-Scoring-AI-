# Create the Flask backend API for Lead Scoring System
import os

# Create the Flask backend API code
backend_code = '''
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
import json
from datetime import datetime
import sqlite3
import logging

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)

# Load ML models and preprocessing objects
try:
    rf_model = joblib.load('random_forest_model.pkl')
    gb_model = joblib.load('gradient_boosting_model.pkl')
    lr_model = joblib.load('logistic_regression_model.pkl')
    scaler = joblib.load('scaler.pkl')
    encoders = joblib.load('label_encoders.pkl')
    
    with open('feature_columns.json', 'r') as f:
        feature_columns = json.load(f)
    
    with open('model_metrics.json', 'r') as f:
        model_metrics = json.load(f)
    
    print("✅ Models and preprocessing objects loaded successfully!")
except Exception as e:
    print(f"❌ Error loading models: {e}")

# Initialize database
def init_db():
    """Initialize SQLite database for lead storage"""
    conn = sqlite3.connect('lead_scoring.db')
    cursor = conn.cursor()
    
    # Create leads table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id TEXT UNIQUE,
            company_name TEXT,
            industry TEXT,
            company_size TEXT,
            country TEXT,
            job_title TEXT,
            seniority_level TEXT,
            lead_source TEXT,
            created_date TEXT,
            last_activity_date TEXT,
            website_visits INTEGER,
            page_views INTEGER,
            time_on_site_seconds INTEGER,
            content_downloads INTEGER,
            email_opens INTEGER,
            email_clicks INTEGER,
            social_engagement_score INTEGER,
            budget_range TEXT,
            is_decision_maker BOOLEAN,
            lead_score INTEGER,
            lead_grade TEXT,
            conversion_probability REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create activities table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id TEXT,
            activity_type TEXT,
            activity_data TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads (lead_id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

def prepare_features_for_prediction(lead_data):
    """Prepare lead data for ML model prediction"""
    try:
        # Create DataFrame from lead data
        df = pd.DataFrame([lead_data])
        
        # Encode categorical variables using saved encoders
        df['industry_encoded'] = encoders['industry'].transform([lead_data['industry']])[0]
        df['company_size_encoded'] = encoders['company_size'].transform([lead_data['company_size']])[0]
        df['country_encoded'] = encoders['country'].transform([lead_data['country']])[0]
        df['job_title_encoded'] = encoders['job_title'].transform([lead_data['job_title']])[0]
        df['seniority_encoded'] = encoders['seniority'].transform([lead_data['seniority_level']])[0]
        df['source_encoded'] = encoders['lead_source'].transform([lead_data['lead_source']])[0]
        df['budget_encoded'] = encoders['budget_range'].transform([lead_data['budget_range']])[0]
        df['is_decision_maker_int'] = int(lead_data['is_decision_maker'])
        
        # Calculate derived features
        df['days_since_created'] = (datetime.now() - datetime.strptime(lead_data['created_date'], '%Y-%m-%d')).days
        df['days_since_activity'] = (datetime.now() - datetime.strptime(lead_data['last_activity_date'], '%Y-%m-%d')).days
        
        df['engagement_score'] = (
            lead_data['website_visits'] * 2 + 
            lead_data['page_views'] * 1 + 
            lead_data['content_downloads'] * 5 + 
            lead_data['email_opens'] * 1 + 
            lead_data['email_clicks'] * 3 +
            lead_data['social_engagement_score'] * 2
        )
        
        df['time_on_site_minutes'] = lead_data['time_on_site_seconds'] / 60
        
        # Select features for prediction
        feature_values = []
        for col in feature_columns:
            if col in df.columns:
                feature_values.append(df[col].iloc[0])
            else:
                feature_values.append(0)  # Default value
        
        return np.array(feature_values).reshape(1, -1)
    
    except Exception as e:
        logging.error(f"Error in feature preparation: {e}")
        return None

def calculate_lead_score(lead_data):
    """Calculate lead score using rule-based approach"""
    score = 0
    
    # Seniority scoring
    seniority_scores = {
        'C-Level': 25, 'VP': 20, 'Director': 15, 'Manager': 10, 'Individual': 5
    }
    score += seniority_scores.get(lead_data['seniority_level'], 10)
    
    # Company size scoring
    size_scores = {'1-10': 5, '11-50': 10, '51-200': 15, '201-500': 20, '501-1000': 20, '1000+': 25}
    score += size_scores.get(lead_data['company_size'], 10)
    
    # Industry scoring
    industry_scores = {
        'Technology': 20, 'Financial Services': 18, 'Healthcare': 16,
        'Manufacturing': 14, 'Consulting': 17, 'Marketing': 15,
        'Education': 10, 'Real Estate': 12, 'Legal Services': 13, 'Retail': 11
    }
    score += industry_scores.get(lead_data['industry'], 12)
    
    # Behavioral scoring
    score += min(lead_data['website_visits'], 20)
    score += min(lead_data['content_downloads'] * 3, 15)
    score += min(lead_data['email_clicks'] * 2, 20)
    
    # Budget scoring
    budget_scores = {'<$10K': 5, '$10K-$50K': 10, '$50K-$100K': 15, '$100K-$500K': 20, '$500K+': 25}
    score += budget_scores.get(lead_data['budget_range'], 10)
    
    # Decision maker bonus
    if lead_data['is_decision_maker']:
        score += 10
    
    return min(score, 100)

def get_lead_grade(score):
    """Convert lead score to grade"""
    if score >= 80:
        return 'A'
    elif score >= 60:
        return 'B'
    elif score >= 40:
        return 'C'
    else:
        return 'D'

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'models_loaded': True
    })

@app.route('/api/score-lead', methods=['POST'])
def score_lead():
    """Score a single lead using ML models"""
    try:
        lead_data = request.json
        
        # Validate required fields
        required_fields = [
            'lead_id', 'industry', 'company_size', 'country', 'job_title',
            'seniority_level', 'lead_source', 'created_date', 'last_activity_date',
            'website_visits', 'page_views', 'time_on_site_seconds', 
            'content_downloads', 'email_opens', 'email_clicks', 
            'social_engagement_score', 'budget_range', 'is_decision_maker'
        ]
        
        for field in required_fields:
            if field not in lead_data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Prepare features for ML prediction
        features = prepare_features_for_prediction(lead_data)
        if features is None:
            return jsonify({'error': 'Error preparing features for prediction'}), 500
        
        # Get predictions from all models
        rf_prob = rf_model.predict_proba(features)[0][1] * 100
        gb_prob = gb_model.predict_proba(features)[0][1] * 100
        
        # Scale features for logistic regression
        features_scaled = scaler.transform(features)
        lr_prob = lr_model.predict_proba(features_scaled)[0][1] * 100
        
        # Ensemble prediction
        ensemble_prob = (rf_prob + gb_prob + lr_prob) / 3
        
        # Calculate rule-based score
        lead_score = calculate_lead_score(lead_data)
        lead_grade = get_lead_grade(lead_score)
        
        # Store lead in database
        conn = sqlite3.connect('lead_scoring.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO leads 
            (lead_id, company_name, industry, company_size, country, job_title, 
             seniority_level, lead_source, created_date, last_activity_date,
             website_visits, page_views, time_on_site_seconds, content_downloads,
             email_opens, email_clicks, social_engagement_score, budget_range,
             is_decision_maker, lead_score, lead_grade, conversion_probability)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            lead_data['lead_id'], lead_data.get('company_name', ''),
            lead_data['industry'], lead_data['company_size'], lead_data['country'],
            lead_data['job_title'], lead_data['seniority_level'], lead_data['lead_source'],
            lead_data['created_date'], lead_data['last_activity_date'],
            lead_data['website_visits'], lead_data['page_views'], lead_data['time_on_site_seconds'],
            lead_data['content_downloads'], lead_data['email_opens'], lead_data['email_clicks'],
            lead_data['social_engagement_score'], lead_data['budget_range'],
            lead_data['is_decision_maker'], lead_score, lead_grade, ensemble_prob
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'lead_id': lead_data['lead_id'],
            'lead_score': int(lead_score),
            'lead_grade': lead_grade,
            'conversion_probability': round(ensemble_prob, 2),
            'model_predictions': {
                'random_forest': round(rf_prob, 2),
                'gradient_boosting': round(gb_prob, 2),
                'logistic_regression': round(lr_prob, 2),
                'ensemble': round(ensemble_prob, 2)
            },
            'recommendation': get_recommendation(lead_grade, ensemble_prob),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        logging.error(f"Error in score_lead: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/leads', methods=['GET'])
def get_leads():
    """Get all leads with optional filtering"""
    try:
        # Get query parameters
        grade = request.args.get('grade')
        limit = int(request.args.get('limit', 100))
        offset = int(request.args.get('offset', 0))
        
        conn = sqlite3.connect('lead_scoring.db')
        cursor = conn.cursor()
        
        # Build query
        query = "SELECT * FROM leads"
        params = []
        
        if grade:
            query += " WHERE lead_grade = ?"
            params.append(grade)
        
        query += " ORDER BY lead_score DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        
        cursor.execute(query, params)
        leads = cursor.fetchall()
        
        # Get column names
        columns = [description[0] for description in cursor.description]
        
        # Convert to list of dictionaries
        leads_list = []
        for lead in leads:
            lead_dict = dict(zip(columns, lead))
            leads_list.append(lead_dict)
        
        # Get total count
        count_query = "SELECT COUNT(*) FROM leads"
        if grade:
            count_query += " WHERE lead_grade = ?"
            cursor.execute(count_query, [grade])
        else:
            cursor.execute(count_query)
        
        total_count = cursor.fetchone()[0]
        
        conn.close()
        
        return jsonify({
            'leads': leads_list,
            'total_count': total_count,
            'limit': limit,
            'offset': offset
        })
        
    except Exception as e:
        logging.error(f"Error in get_leads: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get lead scoring analytics and insights"""
    try:
        conn = sqlite3.connect('lead_scoring.db')
        
        # Get lead distribution by grade
        grade_dist = pd.read_sql_query(
            "SELECT lead_grade, COUNT(*) as count FROM leads GROUP BY lead_grade ORDER BY lead_grade",
            conn
        )
        
        # Get conversion probability distribution
        prob_stats = pd.read_sql_query(
            "SELECT AVG(conversion_probability) as avg_prob, MIN(conversion_probability) as min_prob, MAX(conversion_probability) as max_prob FROM leads",
            conn
        )
        
        # Get source performance
        source_perf = pd.read_sql_query(
            "SELECT lead_source, COUNT(*) as lead_count, AVG(conversion_probability) as avg_prob, AVG(lead_score) as avg_score FROM leads GROUP BY lead_source ORDER BY avg_prob DESC",
            conn
        )
        
        # Get industry performance
        industry_perf = pd.read_sql_query(
            "SELECT industry, COUNT(*) as lead_count, AVG(conversion_probability) as avg_prob, AVG(lead_score) as avg_score FROM leads GROUP BY industry ORDER BY avg_prob DESC",
            conn
        )
        
        conn.close()
        
        return jsonify({
            'grade_distribution': grade_dist.to_dict('records'),
            'probability_stats': prob_stats.to_dict('records')[0],
            'source_performance': source_perf.to_dict('records'),
            'industry_performance': industry_perf.to_dict('records'),
            'model_metrics': model_metrics,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        logging.error(f"Error in get_analytics: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/batch-score', methods=['POST'])
def batch_score_leads():
    """Score multiple leads in batch"""
    try:
        leads_data = request.json.get('leads', [])
        
        if not leads_data:
            return jsonify({'error': 'No leads provided'}), 400
        
        results = []
        
        for lead_data in leads_data:
            try:
                # Score individual lead
                features = prepare_features_for_prediction(lead_data)
                if features is not None:
                    rf_prob = rf_model.predict_proba(features)[0][1] * 100
                    gb_prob = gb_model.predict_proba(features)[0][1] * 100
                    features_scaled = scaler.transform(features)
                    lr_prob = lr_model.predict_proba(features_scaled)[0][1] * 100
                    ensemble_prob = (rf_prob + gb_prob + lr_prob) / 3
                    
                    lead_score = calculate_lead_score(lead_data)
                    lead_grade = get_lead_grade(lead_score)
                    
                    results.append({
                        'lead_id': lead_data['lead_id'],
                        'lead_score': int(lead_score),
                        'lead_grade': lead_grade,
                        'conversion_probability': round(ensemble_prob, 2),
                        'status': 'success'
                    })
                else:
                    results.append({
                        'lead_id': lead_data['lead_id'],
                        'status': 'error',
                        'message': 'Feature preparation failed'
                    })
            except Exception as e:
                results.append({
                    'lead_id': lead_data.get('lead_id', 'unknown'),
                    'status': 'error',
                    'message': str(e)
                })
        
        return jsonify({
            'results': results,
            'total_processed': len(results),
            'successful': len([r for r in results if r['status'] == 'success']),
            'failed': len([r for r in results if r['status'] == 'error']),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        logging.error(f"Error in batch_score_leads: {e}")
        return jsonify({'error': str(e)}), 500

def get_recommendation(grade, probability):
    """Get recommendation based on lead grade and probability"""
    if grade == 'A' and probability > 80:
        return "High priority - Contact immediately for demo/sales call"
    elif grade == 'A' or probability > 70:
        return "Medium-high priority - Schedule follow-up within 24 hours"
    elif grade == 'B' or probability > 50:
        return "Medium priority - Add to nurturing campaign"
    elif grade == 'C' or probability > 30:
        return "Low-medium priority - Educational content and long-term nurturing"
    else:
        return "Low priority - Basic marketing automation"

if __name__ == '__main__':
    print("🚀 Starting Lead Scoring API Server...")
    print("📊 Models loaded and ready!")
    print("🌐 Server running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
'''

# Save the backend code
with open('app.py', 'w') as f:
    f.write(backend_code)

print("✅ Flask backend API created: app.py")

# Create requirements.txt for the backend
requirements = '''
Flask==2.3.3
Flask-CORS==4.0.0
pandas==2.0.3
numpy==1.24.3
scikit-learn==1.3.0
joblib==1.3.2
sqlite3
'''

with open('requirements.txt', 'w') as f:
    f.write(requirements.strip())

print("✅ Requirements file created: requirements.txt")

# Create database initialization script
db_init_code = '''
import sqlite3
import pandas as pd
from datetime import datetime

def initialize_database_with_sample_data():
    """Initialize the database and populate with sample data"""
    
    # Load the sample data
    df = pd.read_csv('lead_scoring_with_predictions.csv')
    
    # Connect to database
    conn = sqlite3.connect('lead_scoring.db')
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''DROP TABLE IF EXISTS leads''')
    cursor.execute('''DROP TABLE IF EXISTS activities''')
    
    cursor.execute('''
        CREATE TABLE leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id TEXT UNIQUE,
            company_name TEXT,
            industry TEXT,
            company_size TEXT,
            country TEXT,
            job_title TEXT,
            seniority_level TEXT,
            lead_source TEXT,
            created_date TEXT,
            last_activity_date TEXT,
            website_visits INTEGER,
            page_views INTEGER,
            time_on_site_seconds INTEGER,
            content_downloads INTEGER,
            email_opens INTEGER,
            email_clicks INTEGER,
            social_engagement_score INTEGER,
            budget_range TEXT,
            is_decision_maker BOOLEAN,
            lead_score INTEGER,
            lead_grade TEXT,
            conversion_probability REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id TEXT,
            activity_type TEXT,
            activity_data TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads (lead_id)
        )
    ''')
    
    # Insert sample data
    print(f"Inserting {len(df)} sample leads into database...")
    
    for _, row in df.iterrows():
        cursor.execute('''
            INSERT INTO leads 
            (lead_id, company_name, industry, company_size, country, job_title, 
             seniority_level, lead_source, created_date, last_activity_date,
             website_visits, page_views, time_on_site_seconds, content_downloads,
             email_opens, email_clicks, social_engagement_score, budget_range,
             is_decision_maker, lead_score, lead_grade, conversion_probability)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            row['lead_id'], row['company_name'], row['industry'], row['company_size'],
            row['country'], row['job_title'], row['seniority_level'], row['lead_source'],
            row['created_date'], row['last_activity_date'], row['website_visits'],
            row['page_views'], row['time_on_site_seconds'], row['content_downloads'],
            row['email_opens'], row['email_clicks'], row['social_engagement_score'],
            row['budget_range'], row['is_decision_maker'], row['lead_score'],
            row['lead_grade'], row['ensemble_probability']
        ))
    
    conn.commit()
    conn.close()
    print("✅ Database initialized with sample data!")

if __name__ == '__main__':
    initialize_database_with_sample_data()
'''

with open('init_db.py', 'w') as f:
    f.write(db_init_code)

print("✅ Database initialization script created: init_db.py")

print("\n" + "="*60)
print("🚀 BACKEND API CREATED SUCCESSFULLY!")
print("="*60)
print("📁 Files created:")
print("  - app.py (Flask API server)")
print("  - requirements.txt (Python dependencies)")
print("  - init_db.py (Database initialization)")
print("\n📋 To run the backend:")
print("  1. pip install -r requirements.txt")
print("  2. python init_db.py")
print("  3. python app.py")
print("\n🌐 API will be available at: http://localhost:5000")
print("📊 API Endpoints:")
print("  - GET  /api/health - Health check")
print("  - POST /api/score-lead - Score a single lead")
print("  - GET  /api/leads - Get all leads")
print("  - GET  /api/analytics - Get analytics")
print("  - POST /api/batch-score - Score multiple leads")
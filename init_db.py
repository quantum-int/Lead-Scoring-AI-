import sqlite3
import pandas as pd
from datetime import datetime

def initialize_database_with_sample_data():
    '''Initialize the database and populate with sample data'''

    # Load the sample data
    df = pd.read_csv('lead_scoring_with_predictions.csv')

    # Connect to database
    conn = sqlite3.connect('lead_scoring.db')
    cursor = conn.cursor()

    # Create tables
    cursor.execute('DROP TABLE IF EXISTS leads')
    cursor.execute('DROP TABLE IF EXISTS activities')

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

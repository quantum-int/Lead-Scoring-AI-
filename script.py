import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import json

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Create synthetic lead scoring data
def generate_lead_data(num_leads=2500):
    """Generate comprehensive synthetic lead data"""
    
    # Company industries and sizes
    industries = ['Technology', 'Healthcare', 'Financial Services', 'Manufacturing', 'Retail', 
                 'Education', 'Real Estate', 'Legal Services', 'Marketing', 'Consulting']
    
    company_sizes = ['1-10', '11-50', '51-200', '201-500', '501-1000', '1000+']
    
    # Job titles and their seniority levels
    job_titles = {
        'C-Level': ['CEO', 'CTO', 'CMO', 'CFO', 'COO'],
        'VP': ['VP Sales', 'VP Marketing', 'VP Operations', 'VP Technology'],
        'Director': ['Director Marketing', 'Director Sales', 'Director IT', 'Director Operations'],
        'Manager': ['Marketing Manager', 'Sales Manager', 'IT Manager', 'Operations Manager'],
        'Individual': ['Marketing Specialist', 'Sales Rep', 'Developer', 'Analyst']
    }
    
    # Lead sources
    lead_sources = ['Website', 'LinkedIn', 'Google Ads', 'Facebook Ads', 'Referral', 
                   'Email Campaign', 'Webinar', 'Trade Show', 'Content Download', 'Demo Request']
    
    # Countries and regions
    countries = ['United States', 'Canada', 'United Kingdom', 'Germany', 'France', 
                'Australia', 'India', 'Japan', 'Brazil', 'Mexico']
    
    leads = []
    
    for i in range(num_leads):
        # Basic lead info
        lead_id = f"LEAD_{i+1:06d}"
        
        # Company info
        industry = random.choice(industries)
        company_size = random.choice(company_sizes)
        country = random.choice(countries)
        
        # Job info
        seniority = random.choice(list(job_titles.keys()))
        job_title = random.choice(job_titles[seniority])
        
        # Lead source
        source = random.choice(lead_sources)
        
        # Dates
        created_date = datetime.now() - timedelta(days=random.randint(0, 365))
        last_activity = created_date + timedelta(days=random.randint(0, 30))
        
        # Behavioral scores (0-100)
        website_visits = random.randint(0, 50)
        page_views = random.randint(0, 100)
        time_on_site = random.randint(0, 1800)  # seconds
        downloads = random.randint(0, 10)
        email_opens = random.randint(0, 20)
        email_clicks = random.randint(0, 15)
        social_engagement = random.randint(0, 25)
        
        # Demographic scores
        budget_range = random.choice(['<$10K', '$10K-$50K', '$50K-$100K', '$100K-$500K', '$500K+'])
        decision_maker = random.choice([True, False])
        
        # Calculate conversion probability based on features
        base_prob = 0.1
        
        # Industry multipliers
        industry_multipliers = {
            'Technology': 1.8, 'Financial Services': 1.6, 'Healthcare': 1.4,
            'Manufacturing': 1.2, 'Consulting': 1.5, 'Marketing': 1.3,
            'Education': 0.8, 'Real Estate': 1.0, 'Legal Services': 1.1, 'Retail': 0.9
        }
        
        # Seniority multipliers
        seniority_multipliers = {
            'C-Level': 2.0, 'VP': 1.8, 'Director': 1.5, 'Manager': 1.2, 'Individual': 0.8
        }
        
        # Source multipliers
        source_multipliers = {
            'Demo Request': 3.0, 'Referral': 2.5, 'Webinar': 2.0, 'Content Download': 1.8,
            'LinkedIn': 1.5, 'Website': 1.2, 'Email Campaign': 1.0, 'Google Ads': 1.1,
            'Facebook Ads': 0.9, 'Trade Show': 1.6
        }
        
        prob = base_prob
        prob *= industry_multipliers.get(industry, 1.0)
        prob *= seniority_multipliers.get(seniority, 1.0)
        prob *= source_multipliers.get(source, 1.0)
        
        # Behavioral impact
        if website_visits > 10:
            prob *= 1.3
        if page_views > 20:
            prob *= 1.2
        if downloads > 3:
            prob *= 1.4
        if email_opens > 10:
            prob *= 1.3
        if email_clicks > 5:
            prob *= 1.5
        
        # Budget impact
        budget_multipliers = {
            '<$10K': 0.5, '$10K-$50K': 0.8, '$50K-$100K': 1.2, '$100K-$500K': 1.5, '$500K+': 2.0
        }
        prob *= budget_multipliers.get(budget_range, 1.0)
        
        if decision_maker:
            prob *= 1.4
        
        # Cap probability
        prob = min(prob, 0.95)
        
        # Determine conversion
        converted = random.random() < prob
        
        # Calculate lead score (0-100)
        lead_score = 0
        
        # Demographic scoring
        if seniority == 'C-Level':
            lead_score += 25
        elif seniority == 'VP':
            lead_score += 20
        elif seniority == 'Director':
            lead_score += 15
        elif seniority == 'Manager':
            lead_score += 10
        else:
            lead_score += 5
            
        # Company size scoring
        size_scores = {'1-10': 5, '11-50': 10, '51-200': 15, '201-500': 20, '501-1000': 20, '1000+': 25}
        lead_score += size_scores.get(company_size, 10)
        
        # Industry scoring
        industry_scores = {
            'Technology': 20, 'Financial Services': 18, 'Healthcare': 16,
            'Manufacturing': 14, 'Consulting': 17, 'Marketing': 15,
            'Education': 10, 'Real Estate': 12, 'Legal Services': 13, 'Retail': 11
        }
        lead_score += industry_scores.get(industry, 12)
        
        # Behavioral scoring
        lead_score += min(website_visits, 20)
        lead_score += min(downloads * 3, 15)
        lead_score += min(email_clicks * 2, 20)
        
        # Cap at 100
        lead_score = min(lead_score, 100)
        
        # Determine lead grade
        if lead_score >= 80:
            grade = 'A'
        elif lead_score >= 60:
            grade = 'B'
        elif lead_score >= 40:
            grade = 'C'
        else:
            grade = 'D'
        
        # Revenue potential
        if converted:
            base_revenue = random.uniform(5000, 100000)
            if budget_range == '$500K+':
                revenue = base_revenue * random.uniform(2, 5)
            elif budget_range == '$100K-$500K':
                revenue = base_revenue * random.uniform(1.5, 3)
            elif budget_range == '$50K-$100K':
                revenue = base_revenue * random.uniform(1, 2)
            else:
                revenue = base_revenue
        else:
            revenue = 0
        
        lead = {
            'lead_id': lead_id,
            'company_name': f"Company_{i+1:04d}",
            'industry': industry,
            'company_size': company_size,
            'country': country,
            'job_title': job_title,
            'seniority_level': seniority,
            'lead_source': source,
            'created_date': created_date.strftime('%Y-%m-%d'),
            'last_activity_date': last_activity.strftime('%Y-%m-%d'),
            'website_visits': website_visits,
            'page_views': page_views,
            'time_on_site_seconds': time_on_site,
            'content_downloads': downloads,
            'email_opens': email_opens,
            'email_clicks': email_clicks,
            'social_engagement_score': social_engagement,
            'budget_range': budget_range,
            'is_decision_maker': decision_maker,
            'lead_score': int(lead_score),
            'lead_grade': grade,
            'converted': converted,
            'revenue': round(revenue, 2) if converted else 0,
            'conversion_probability': round(prob * 100, 1)
        }
        
        leads.append(lead)
    
    return leads

# Generate the data
print("Generating synthetic lead data...")
lead_data = generate_lead_data(2500)

# Convert to DataFrame
df = pd.DataFrame(lead_data)

print(f"Generated {len(df)} leads")
print("\nDataset Overview:")
print(df.info())
print("\nSample data:")
print(df.head())

# Save the data
df.to_csv('lead_scoring_data.csv', index=False)
print("\nData saved to lead_scoring_data.csv")

# Print some statistics
print(f"\nData Statistics:")
print(f"Total Leads: {len(df)}")
print(f"Converted Leads: {df['converted'].sum()}")
print(f"Conversion Rate: {df['converted'].mean():.2%}")
print(f"Average Lead Score: {df['lead_score'].mean():.1f}")
print(f"Total Revenue: ${df['revenue'].sum():,.2f}")

print("\nLead Grade Distribution:")
print(df['lead_grade'].value_counts())
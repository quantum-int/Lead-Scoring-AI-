# Create Machine Learning models for lead scoring
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import pickle
import joblib
import json

# Load the data
df = pd.read_csv('lead_scoring_data.csv')

print("Building Machine Learning models for Lead Scoring...")
print(f"Dataset shape: {df.shape}")

# Prepare features for ML models
def prepare_features(df):
    """Prepare features for machine learning models"""
    df_ml = df.copy()
    
    # Encode categorical variables
    le_industry = LabelEncoder()
    le_company_size = LabelEncoder()
    le_country = LabelEncoder()
    le_job_title = LabelEncoder()
    le_seniority = LabelEncoder()
    le_source = LabelEncoder()
    le_budget = LabelEncoder()
    
    df_ml['industry_encoded'] = le_industry.fit_transform(df_ml['industry'])
    df_ml['company_size_encoded'] = le_company_size.fit_transform(df_ml['company_size'])
    df_ml['country_encoded'] = le_country.fit_transform(df_ml['country'])
    df_ml['job_title_encoded'] = le_job_title.fit_transform(df_ml['job_title'])
    df_ml['seniority_encoded'] = le_seniority.fit_transform(df_ml['seniority_level'])
    df_ml['source_encoded'] = le_source.fit_transform(df_ml['lead_source'])
    df_ml['budget_encoded'] = le_budget.fit_transform(df_ml['budget_range'])
    df_ml['is_decision_maker_int'] = df_ml['is_decision_maker'].astype(int)
    
    # Create additional features
    df_ml['days_since_created'] = pd.to_datetime('2025-09-30') - pd.to_datetime(df_ml['created_date'])
    df_ml['days_since_created'] = df_ml['days_since_created'].dt.days
    
    df_ml['days_since_activity'] = pd.to_datetime('2025-09-30') - pd.to_datetime(df_ml['last_activity_date'])
    df_ml['days_since_activity'] = df_ml['days_since_activity'].dt.days
    
    df_ml['engagement_score'] = (
        df_ml['website_visits'] * 2 + 
        df_ml['page_views'] * 1 + 
        df_ml['content_downloads'] * 5 + 
        df_ml['email_opens'] * 1 + 
        df_ml['email_clicks'] * 3 +
        df_ml['social_engagement_score'] * 2
    )
    
    df_ml['time_on_site_minutes'] = df_ml['time_on_site_seconds'] / 60
    
    # Feature selection for modeling
    feature_columns = [
        'industry_encoded', 'company_size_encoded', 'country_encoded',
        'job_title_encoded', 'seniority_encoded', 'source_encoded', 'budget_encoded',
        'is_decision_maker_int', 'website_visits', 'page_views', 'time_on_site_minutes',
        'content_downloads', 'email_opens', 'email_clicks', 'social_engagement_score',
        'engagement_score', 'days_since_created', 'days_since_activity'
    ]
    
    # Store encoders
    encoders = {
        'industry': le_industry,
        'company_size': le_company_size,
        'country': le_country,
        'job_title': le_job_title,
        'seniority': le_seniority,
        'lead_source': le_source,
        'budget_range': le_budget
    }
    
    return df_ml, feature_columns, encoders

# Prepare the data
df_ml, feature_columns, encoders = prepare_features(df)

# Features and target
X = df_ml[feature_columns]
y = df_ml['converted']

print(f"Features shape: {X.shape}")
print(f"Target distribution: {y.value_counts()}")

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train multiple models
models = {}
model_metrics = {}

print("\nTraining models...")

# 1. Random Forest
print("Training Random Forest...")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_proba = rf_model.predict_proba(X_test)[:, 1]

models['random_forest'] = rf_model
model_metrics['random_forest'] = {
    'accuracy': accuracy_score(y_test, rf_pred),
    'precision': precision_score(y_test, rf_pred),
    'recall': recall_score(y_test, rf_pred),
    'f1_score': f1_score(y_test, rf_pred),
    'auc_roc': roc_auc_score(y_test, rf_proba)
}

# 2. Gradient Boosting
print("Training Gradient Boosting...")
gb_model = GradientBoostingClassifier(n_estimators=100, random_state=42, max_depth=6)
gb_model.fit(X_train, y_train)
gb_pred = gb_model.predict(X_test)
gb_proba = gb_model.predict_proba(X_test)[:, 1]

models['gradient_boosting'] = gb_model
model_metrics['gradient_boosting'] = {
    'accuracy': accuracy_score(y_test, gb_pred),
    'precision': precision_score(y_test, gb_pred),
    'recall': recall_score(y_test, gb_pred),
    'f1_score': f1_score(y_test, gb_pred),
    'auc_roc': roc_auc_score(y_test, gb_proba)
}

# 3. Logistic Regression
print("Training Logistic Regression...")
lr_model = LogisticRegression(random_state=42, max_iter=1000)
lr_model.fit(X_train_scaled, y_train)
lr_pred = lr_model.predict(X_test_scaled)
lr_proba = lr_model.predict_proba(X_test_scaled)[:, 1]

models['logistic_regression'] = lr_model
model_metrics['logistic_regression'] = {
    'accuracy': accuracy_score(y_test, lr_pred),
    'precision': precision_score(y_test, lr_pred),
    'recall': recall_score(y_test, lr_pred),
    'f1_score': f1_score(y_test, lr_pred),
    'auc_roc': roc_auc_score(y_test, lr_proba)
}

# Print model performance
print("\n" + "="*60)
print("MODEL PERFORMANCE COMPARISON")
print("="*60)

for model_name, metrics in model_metrics.items():
    print(f"\n{model_name.upper().replace('_', ' ')}:")
    print(f"  Accuracy:  {metrics['accuracy']:.4f}")
    print(f"  Precision: {metrics['precision']:.4f}")
    print(f"  Recall:    {metrics['recall']:.4f}")
    print(f"  F1-Score:  {metrics['f1_score']:.4f}")
    print(f"  AUC-ROC:   {metrics['auc_roc']:.4f}")

# Find best model based on F1 score
best_model_name = max(model_metrics.keys(), key=lambda k: model_metrics[k]['f1_score'])
best_model = models[best_model_name]

print(f"\n🏆 BEST MODEL: {best_model_name.upper().replace('_', ' ')}")
print(f"F1-Score: {model_metrics[best_model_name]['f1_score']:.4f}")

# Feature importance (for tree-based models)
if hasattr(best_model, 'feature_importances_'):
    feature_importance = pd.DataFrame({
        'feature': feature_columns,
        'importance': best_model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\nTop 10 Feature Importances ({best_model_name}):")
    print(feature_importance.head(10))

# Save models and preprocessing objects
print("\nSaving models and preprocessing objects...")

# Save models
joblib.dump(models['random_forest'], 'random_forest_model.pkl')
joblib.dump(models['gradient_boosting'], 'gradient_boosting_model.pkl')
joblib.dump(models['logistic_regression'], 'logistic_regression_model.pkl')

# Save preprocessing objects
joblib.dump(scaler, 'scaler.pkl')
joblib.dump(encoders, 'label_encoders.pkl')

# Save feature columns
with open('feature_columns.json', 'w') as f:
    json.dump(feature_columns, f)

# Save model metrics
with open('model_metrics.json', 'w') as f:
    json.dump(model_metrics, f, indent=2)

print("✅ Models and preprocessing objects saved!")
print(f"✅ Best model: {best_model_name}")

# Create predictions on full dataset for analysis
print("\nGenerating predictions on full dataset...")
full_predictions = {}

# Random Forest predictions
rf_full_proba = models['random_forest'].predict_proba(X)[:, 1]
full_predictions['rf_probability'] = rf_full_proba

# Gradient Boosting predictions  
gb_full_proba = models['gradient_boosting'].predict_proba(X)[:, 1]
full_predictions['gb_probability'] = gb_full_proba

# Logistic Regression predictions
X_scaled = scaler.transform(X)
lr_full_proba = models['logistic_regression'].predict_proba(X_scaled)[:, 1]
full_predictions['lr_probability'] = lr_full_proba

# Add predictions to original dataframe
df_with_predictions = df.copy()
df_with_predictions['rf_probability'] = full_predictions['rf_probability'] * 100
df_with_predictions['gb_probability'] = full_predictions['gb_probability'] * 100
df_with_predictions['lr_probability'] = full_predictions['lr_probability'] * 100

# Ensemble prediction (average of all models)
df_with_predictions['ensemble_probability'] = (
    df_with_predictions['rf_probability'] + 
    df_with_predictions['gb_probability'] + 
    df_with_predictions['lr_probability']
) / 3

# Save enhanced dataset
df_with_predictions.to_csv('lead_scoring_with_predictions.csv', index=False)

print("✅ Enhanced dataset with ML predictions saved!")
print(f"Enhanced dataset shape: {df_with_predictions.shape}")
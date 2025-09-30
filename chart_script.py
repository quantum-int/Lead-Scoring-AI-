import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('lead_scoring_with_predictions.csv')

# Create Lead Score vs Conversion Probability scatter plot
fig = px.scatter(df, 
                x='lead_score', 
                y='conversion_probability',
                color='lead_grade',
                size='revenue',
                hover_data=['industry', 'lead_source', 'converted'],
                title='Lead Score vs Conv Probability',
                labels={
                    'lead_score': 'Lead Score',
                    'conversion_probability': 'Conv Prob (%)',
                    'lead_grade': 'Grade'
                })

# Update layout for professional appearance
fig.update_layout(
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5),
    showlegend=True
)

# Update axes
fig.update_xaxes(title='Lead Score')
fig.update_yaxes(title='Conv Prob (%)')

# Save as both PNG and SVG
fig.write_image("lead_score_scatter.png")
fig.write_image("lead_score_scatter.svg", format="svg")

print("Chart saved successfully!")
print(f"Data points: {len(df)}")
print(f"Lead grades: {df['lead_grade'].value_counts().to_dict()}")
print(f"Conversion rate: {(df['converted'].sum() / len(df) * 100):.1f}%")
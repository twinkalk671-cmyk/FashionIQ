# FashionIQ — Fashion Retail Intelligence & Analytics
## Live Demo
[Launch FashionIQ Dashboard](https://fashioniq-analytics.streamlit.app/)
## Project Overview
FashionIQ is an interactive fashion retail analytics dashboard designed to analyze sales performance, customer satisfaction, purchasing patterns, and historical revenue trends using data analytics and machine learning.

## Key Features
- Interactive retail analytics dashboard
- Dynamic product, payment method, and date filters
- Revenue and transaction KPI cards
- Product revenue analysis
- Monthly revenue trends and growth analysis
- Payment method distribution
- Customer satisfaction analysis
- Automated business insights
- Revenue forecasting using Linear Regression
- Model evaluation using MAE, RMSE, and R²
- Filtered dataset export in CSV format
- Luxury-inspired dark user interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data processing |
| NumPy | Numerical computation |
| Plotly | Interactive visualization |
| Streamlit | Dashboard development |
| Scikit-learn | Machine learning |
| HTML & CSS | UI customization |
| Git & GitHub | Version control |

## Machine Learning
- Algorithm: Linear Regression
- Learning Type: Supervised Learning
- Objective: Revenue forecasting
- Evaluation Metrics: MAE, RMSE, R² Score
- Validation: Chronological train-test split

## Installation and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## Limitations
The forecasting model is a baseline statistical model. Prediction reliability depends on historical data quality, availability, and completeness. Forecasts are estimates, not guaranteed business outcomes.
A negative R² score indicates poor predictive performance. The forecasting module is intended for exploratory analysis rather than production-level business decisions.
## Future Scope
- Advanced forecasting algorithms
- Customer behavior prediction
- Product recommendation systems
- Database integration
- Real-time retail analytics

## Developer
Twinkle Kumari  
BCA | DIT University

**Domains:** Data Analytics, Data Science, Machine Learning and Business Intelligence.

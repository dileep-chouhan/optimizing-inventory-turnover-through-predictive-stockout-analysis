import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
num_products = 5
num_days = 365
# Generate synthetic sales data with seasonality and trend
dates = pd.date_range(start='2022-01-01', periods=num_days)
sales_data = []
for i in range(num_products):
    trend = np.linspace(100, 150, num_days) # Upward trend
    seasonality = 20 * np.sin(2 * np.pi * np.arange(num_days) / 365) # Yearly seasonality
    noise = np.random.normal(0, 15, num_days) # Random noise
    sales = trend + seasonality + noise
    sales_data.append(sales)
df = pd.DataFrame({'Date': dates, 'Product_ID': np.repeat(range(1, num_products + 1), num_days), 'Sales': np.concatenate(sales_data)})
# Add external factors (e.g., promotions, holidays) -  Simplified example
df['Promotion'] = np.random.choice([0, 1], size=len(df), p=[0.9, 0.1]) # 10% chance of promotion
df['Holiday'] = np.random.choice([0, 1], size=len(df), p=[0.95, 0.05]) # 5% chance of holiday
# --- 2. Data Cleaning and Feature Engineering ---
# Simple data cleaning (handling potential negative sales)
df['Sales'] = df['Sales'].clip(lower=0) # Replace negative sales with 0
# --- 3. Predictive Modeling (ARIMA for demonstration) ---
# Example using ARIMA for a single product.  A more robust solution would involve more advanced time series methods or machine learning.
product_id = 1
product_data = df[df['Product_ID'] == product_id].set_index('Date')['Sales']
model = sm.tsa.ARIMA(product_data, order=(1, 1, 1)) # Simple ARIMA model. Order needs tuning.
results = model.fit()
predictions = results.predict(start=len(product_data), end=len(product_data) + 30) # Predict next 30 days
# --- 4. Visualization ---
plt.figure(figsize=(12, 6))
plt.plot(product_data, label='Actual Sales')
plt.plot(predictions, label='Predicted Sales')
plt.title(f'Sales Prediction for Product {product_id}')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.legend()
plt.grid(True)
plt.tight_layout()
output_filename = 'sales_prediction.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 5. Reorder Point Optimization (Simplified Example) ---
# This section would typically involve more sophisticated inventory management techniques.
# Here, we just demonstrate a basic reorder point calculation based on average sales and safety stock.
avg_sales = product_data.mean()
safety_stock = 2 * product_data.std() # Simple safety stock calculation.  Needs refinement.
reorder_point = avg_sales + safety_stock
print(f"\nReorder point for Product {product_id}: {reorder_point:.2f}")
#Note:  This is a simplified example.  A real-world application would require more sophisticated models, feature engineering, model evaluation, and hyperparameter tuning.  External factors would need to be more comprehensively integrated.
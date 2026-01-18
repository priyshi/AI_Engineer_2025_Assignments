import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import PolynomialFeatures
import math
import numpy as np

##Step 1️⃣ Data Exploration

# Load dataset
df = pd.read_csv("sales_data_1.csv")

# Select required columns
X = df[['Advertising_Spend']]
y = df['Total Amount']

# Summary statistics
print(df[['Advertising_Spend', 'Total Amount']].describe())

# Scatter plot
plt.scatter(X, y)
plt.xlabel("Advertising_Spend")
plt.ylabel("Sales")
plt.title("Advertising_Spend vs Sales")
plt.show()

##Step 2️⃣ Baseline Model – Linear Regression

# Linear model
linear_model = LinearRegression()
linear_model.fit(X, y)

# Predictions
y_pred_linear = linear_model.predict(X)

# Evaluation
mse_linear = mean_squared_error(y, y_pred_linear)
r2_linear = r2_score(y, y_pred_linear)

print("Linear Regression MSE:", mse_linear)
print("Linear Regression R²:", r2_linear)

#Linear Regression Plot
plt.scatter(X, y, label="Actual Data")
plt.plot(X, y_pred_linear, color='red', label="Linear Regression")
plt.xlabel("Advertising_Spend")
plt.ylabel("Total Amount")
plt.legend()
plt.title("Linear Regression Fit")
plt.show()

## Step 3️⃣ Polynomial Feature Transformation

poly2 = PolynomialFeatures(degree=2)
poly3 = PolynomialFeatures(degree=3)

X_poly2 = poly2.fit_transform(X)
X_poly3 = poly3.fit_transform(X)

##Step 4️⃣ Polynomial Regression Model Training
# Degree 2 model
poly2_model = LinearRegression()
poly2_model.fit(X_poly2, y)
y_pred_poly2 = poly2_model.predict(X_poly2)

# Degree 3 model
poly3_model = LinearRegression()
poly3_model.fit(X_poly3, y)
y_pred_poly3 = poly3_model.predict(X_poly3)

##Step 5️⃣ Model Evaluation & Comparison

mse_poly2 = mean_squared_error(y, y_pred_poly2)
r2_poly2 = r2_score(y, y_pred_poly2)

mse_poly3 = mean_squared_error(y, y_pred_poly3)
r2_poly3 = r2_score(y, y_pred_poly3)

comparison = pd.DataFrame({
    "Model": ["Linear Regression", "Polynomial (Degree 2)", "Polynomial (Degree 3)"],
    "MSE": [mse_linear, mse_poly2, mse_poly3],
    "RMSE": [math.sqrt(mse_linear), math.sqrt(mse_poly2), math.sqrt(mse_poly3)],
    "R² Score": [r2_linear, r2_poly2, r2_poly3]
})

print(comparison)

##Step 6️⃣ Visualization (Final Comparison)

# Sort X for smooth curve
sorted_idx = np.argsort(X.values.flatten())
X_sorted = X.values[sorted_idx]

plt.scatter(X, y, label="Actual Data")

plt.plot(X, y_pred_linear, color='red', label="Linear Regression")

plt.plot(
    X_sorted,
    y_pred_poly2[sorted_idx],
    color='green',
    label="Polynomial Regression (Degree 2)"
)

plt.xlabel("Advertising_Spend")
plt.ylabel("Total Amount")
plt.title("Linear vs Polynomial Regression")
plt.legend()
plt.show()

##Step 7️⃣ User Input Prediction

# Take runtime input
ad_spend = float(input("Enter new Advertising_Spend value: "))

# Convert runtime input to DataFrame (IMPORTANT)
new_data = pd.DataFrame(
    {'Advertising_Spend': [ad_spend]}
)

# Linear Regression prediction
linear_prediction = linear_model.predict(new_data)
print("Linear Regression Prediction:", linear_prediction[0])

# Polynomial Regression prediction
poly_data = poly2.transform(new_data)
poly_prediction = poly2_model.predict(poly_data)
print("Polynomial Regression Prediction:", poly_prediction[0])

import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    'Square_Feet': [1000, 1500, 1800, 2400, 3000],
    'Bedrooms': [2, 3, 3, 4, 5],
    'Bathrooms': [1, 2, 2, 3, 4],
    'Price': [200000, 300000, 360000, 450000, 600000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Features and target
X = df[['Square_Feet', 'Bedrooms', 'Bathrooms']]
y = df['Price']

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# User input
sqft = int(input("Enter square feet: "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = int(input("Enter number of bathrooms: "))

# Predict price
prediction = model.predict([[sqft, bedrooms, bathrooms]])

# Output result
print("Predicted House Price:", round(prediction[0], 2))
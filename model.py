import numpy as np
from sklearn.linear_model import LinearRegression

# Training data (hours vs marks)
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([35, 50, 65, 80, 95])

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Prediction function
def predict(hours):
    return model.predict([[hours]])[0]
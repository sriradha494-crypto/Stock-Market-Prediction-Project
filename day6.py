import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
data = pd.read_csv("AAPL.csv")

# Features (Input)
X = data[["Open", "High", "Low", "Volume"]]

# Target (Output)
y = data["Close"]

# Display the first five rows of features
print(X.head())

# Display the first five target values
print(y.head())

# Split the dataset into training and testing data
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Print the sizes
print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)
print("Training Target:", y_train.shape)
print("Testing Target:", y_test.shape)

# Import Linear Regression Model
from sklearn.linear_model import LinearRegression

# Create the model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

print("Model trained successfully!")

# Predict the Close Price
predictions = model.predict(X_test)

# Print first 5 predictions
print("First 5 Predictions:")
print(predictions[:5])

# Compare Actual and Predicted Values
comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions
})

print("\nActual vs Predicted:")
print(comparison.head())

# Calculate Accuracy
from sklearn.metrics import r2_score

accuracy = r2_score(y_test, predictions)
print("\nModel Accuracy (R² Score):", accuracy)

# Calculate Mean Absolute Error (MAE)
from sklearn.metrics import mean_absolute_error

mae = mean_absolute_error(y_test, predictions)
print("Mean Absolute Error:", mae)

# Plot Actual vs Predicted Values
plt.figure(figsize=(10,5))
plt.plot(y_test.values[:100], label="Actual")
plt.plot(predictions[:100], label="Predicted")
plt.title("Actual vs Predicted Stock Prices")
plt.xlabel("Sample Number")
plt.ylabel("Close Price")
plt.legend()
plt.show()
import pandas as pd
#read the dataset
data = pd.read_csv("AAPL.csv")
# check for missing values in the dataset
print(data.isnull().sum())
import matplotlib.pyplot as plt
plt.plot(data["Close"])
plt.title("AAPL Closing price")
plt.xlabel("Days")
plt.ylabel("Closing price")
plt.show()
print(data.columns)
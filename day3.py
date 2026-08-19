import pandas as pd
#read the CSV file
data = pd.read_csv("AAPL.csv")
#show the first 5 rows of the data
print(data.head())
#show the last 5 rows of the data
print(data.tail())
#show the number of rows and columns in the data
print(data.shape)
#show the column names in the data
print(data.columns)
#show information about the dataset
print(data.info())
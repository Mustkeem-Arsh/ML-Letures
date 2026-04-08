# This is for pandas intro 

import pandas as pd 

# Data path
path = r'I:\PROGRAMMING\Data Science\Machine Learning\ML Letures\ML-Letures\sample_data_analysis.csv'

# Reading spreadsheet/data
data = pd.read_csv(path)

# Convert our Data set into dataFrame
df = pd.DataFrame(data)

print(df,"\n")
print(type(df))



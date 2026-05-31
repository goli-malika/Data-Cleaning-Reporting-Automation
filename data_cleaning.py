import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# Data Cleaning
df = df.drop_duplicates()
df = df.fillna(df.mean(numeric_only=True))

# Generate Report
print("Dataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nSummary Statistics:")
print(df.describe())

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# Visualization
numeric_cols = df.select_dtypes(include=['number']).columns

if len(numeric_cols) > 0:
    df[numeric_cols[0]].hist()
    plt.title("Data Distribution")
    plt.xlabel(numeric_cols[0])
    plt.ylabel("Frequency")
    plt.show()

print("Cleaning and Reporting Completed!")

#output
#Pclass         0
#Age            0
#Fare           0
#dtype: int64

#Summary Statistics:
#PassengerId   Survived     Pclass        Age       Fare
#count     10.00000  10.000000  10.000000  10.000000  10.000000
#mean       5.50000   0.500000   2.300000  28.375000  27.019000
#std        3.02765   0.527046   0.948683  14.070754  23.601634
#min        1.00000   0.000000   1.000000   2.000000   7.250000
#25%        3.25000   0.000000   1.250000  23.250000   8.152500
#50%        5.50000   0.500000   3.000000  28.375000  16.100000
#75%        7.75000   1.000000   3.000000  35.000000  46.412500
#max       10.00000   1.000000   3.000000  54.000000  71.280000
#Cleaning and Reporting Completed!
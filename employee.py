import pandas as pd
# Create employee dataset
data = {
    "Emp Name": ["101", "102", "103", "104", "105"],
    "EmpName": ["Sai", "Puri", "Ranjith", "Vishal", "Abhi"],
    "Salary": [25000, 35000, 28000, 19000, 21000]
}
# Convert into DataFrame
df = pd.DataFrame(data)
#display dataset
print(df)
# Save dataset into CSV file
df.to_csv( path_or_buf="emp.csv", index=False)
print("Dataset created successfully!")
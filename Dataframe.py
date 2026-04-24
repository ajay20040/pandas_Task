import pandas as pd

# Create a dataset
data = {
    "Name": ["Ajay", "Kumar", "Ravi", "Priya", "Sneha"],
    "Maths": [85, 90, 78, 92, 88],
    "Science": [80, 85, 75, 95, 82],
    "English": [78, 88, 74, 90, 85]
}

# Create DataFrame
df = pd.DataFrame(data)


# Display the DataFrame
print("Student Data:\n", df)

# Add a new column - Total Marks
df["Total"] = df["Maths"] + df["Science"] + df["English"]

# Add the Average of  column
df["Average"] = df["Total"] / 3
print("\nData with Total & Average:\n", df)
# Filter  the students with average > 85
top_students = df[df["Average"] > 85]
print("\nTop Students:\n", top_students)

# Print the statistics.
print("\nStatistics:\n", df.describe())
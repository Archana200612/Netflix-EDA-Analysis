
# ==========================================
# THIRANEX - NETFLIX DATA CLEANING
# ==========================================

import pandas as pd
import os

# Load original dataset
data = pd.read_csv("dataset/netflix_titles.csv")

print("Original Dataset Shape:", data.shape)

# 1. Remove duplicate records
data = data.drop_duplicates()

# 2. Remove extra spaces from text columns
text_columns = [
    "show_id", "type", "title", "director",
    "cast", "country", "date_added", "rating",
    "duration", "listed_in", "description"
]

for column in text_columns:
    data[column] = data[column].str.strip()
# 3. Handle missing values
columns_to_fill = [
    "director",
    "cast",
    "country",
    "rating",
    "duration"
]

for column in columns_to_fill:
    data[column] = data[column].fillna("Unknown")

# 4. Convert date_added into datetime format
data["date_added"] = pd.to_datetime(
    data["date_added"],
    format="%B %d, %Y",
    errors="coerce"
)

# 5. Extract year and month from date_added
data["date_added_year"] = data["date_added"].dt.year
data["date_added_month"] = data["date_added"].dt.month_name()

# 6. Check missing values after cleaning
print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(data.isnull().sum())

# 7. Check duplicates
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicates:", data.duplicated().sum())

# 8. Save cleaned dataset
os.makedirs("dataset", exist_ok=True)

data.to_csv("dataset/cleaned_netflix_titles.csv", index=False)

print("\n========== CLEANING SUMMARY ==========")
print("Cleaned Dataset Shape:", data.shape)
print("Cleaned dataset saved successfully!")



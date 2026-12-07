
# ==========================================
# THIRANEX - NETFLIX EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
import numpy as np

# Load Dataset
data = pd.read_csv("dataset/netflix_titles.csv")

# Display first 5 rows
print("\n========== FIRST 5 ROWS ==========")
print(data.head())

# Dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows:", data.shape[0])
print("Columns:", data.shape[1])

# Column information
print("\n========== DATASET INFORMATION ==========")
data.info()

# Statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(data.describe(include="all"))

# Missing values
print("\n========== MISSING VALUES ==========")
print(data.isnull().sum())

# Duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print("Duplicates:", data.duplicated().sum())

# Column names
print("\n========== COLUMN NAMES ==========")
print(data.columns.tolist())

print("\nDataset loaded and explored successfully!")

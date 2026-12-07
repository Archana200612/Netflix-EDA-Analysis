
# ==========================================
# THIRANEX - NETFLIX STATISTICAL ANALYSIS
# ==========================================

import pandas as pd
import os

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_netflix_titles.csv")

print("\n========== NETFLIX STATISTICAL ANALYSIS ==========")

# 1. Basic statistics
print("\n1. BASIC DATASET INFORMATION")
print("Total Titles:", len(data))
print("Total Movies:", (data["type"] == "Movie").sum())
print("Total TV Shows:", (data["type"] == "TV Show").sum())

# 2. Content type distribution
print("\n2. CONTENT TYPE DISTRIBUTION")
print(data["type"].value_counts())

# 3. Release year analysis
print("\n3. RELEASE YEAR ANALYSIS")
print("Oldest Release Year:", data["release_year"].min())
print("Latest Release Year:", data["release_year"].max())
print("Average Release Year:", round(data["release_year"].mean(), 2))

# 4. Top 10 release years
print("\n4. TOP 10 RELEASE YEARS")
print(data["release_year"].value_counts().head(10))

# 5. Top 10 countries
print("\n5. TOP 10 COUNTRIES")

countries = (
    data[data["country"] != "Unknown"]["country"]
    .str.split(", ")
    .explode()
    .str.strip()
)

print(countries.value_counts().head(10))

# 6. Top 10 directors
print("\n6. TOP 10 DIRECTORS")
print(
    data[data["director"] != "Unknown"]["director"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)

# 7. Rating distribution
print("\n7. CONTENT RATINGS")
print(data["rating"].value_counts().head(15))

# 8. Movie duration analysis
print("\n8. MOVIE DURATION ANALYSIS")

movies = data[data["type"] == "Movie"].copy()

movie_minutes = pd.to_numeric(
    movies["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

print("Average Movie Duration:", round(movie_minutes.mean(), 2), "minutes")
print("Shortest Movie:", movie_minutes.min(), "minutes")
print("Longest Movie:", movie_minutes.max(), "minutes")

# 9. TV Show season analysis
print("\n9. TV SHOW SEASON ANALYSIS")

tv_shows = data[data["type"] == "TV Show"].copy()

seasons = pd.to_numeric(
    tv_shows["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

print("Average Seasons:", round(seasons.mean(), 2))
print("Maximum Seasons:", seasons.max())

# 10. Genre analysis
print("\n10. TOP 10 GENRES")

genres = data["listed_in"].str.split(", ").explode()

print(genres.value_counts().head(10))

# Save statistical summary
os.makedirs("reports", exist_ok=True)

with open("reports/statistical_analysis.txt", "w", encoding="utf-8") as file:
    file.write("THIRANEX - NETFLIX STATISTICAL ANALYSIS\n")
    file.write("=======================================\n\n")

    file.write(f"Total Titles: {len(data)}\n")
    file.write(f"Movies: {(data['type'] == 'Movie').sum()}\n")
    file.write(f"TV Shows: {(data['type'] == 'TV Show').sum()}\n")

    file.write("\nTop 10 Release Years:\n")
    file.write(data["release_year"].value_counts().head(10).to_string())

    file.write("\n\nTop 10 Countries:\n")
    file.write(countries.value_counts().head(10).to_string())

    file.write("\n\nTop 10 Genres:\n")
    file.write(genres.value_counts().head(10).to_string())

print("\nStatistical analysis completed successfully!")
print("Report saved in reports/statistical_analysis.txt")


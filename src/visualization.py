
# ==================================================
# THIRANEX - NETFLIX DATA VISUALIZATION
# Exploratory Data Analysis Project
# ==================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set visualization style
sns.set_theme(style="whitegrid", palette="Set2")

# Create output folder
os.makedirs("visualizations", exist_ok=True)

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_netflix_titles.csv")

print("Netflix Visualization Started...")
print("Dataset Shape:", data.shape)


# --------------------------------------------------
# 1. MOVIES VS TV SHOWS
# --------------------------------------------------

plt.figure(figsize=(8, 6))

type_counts = data["type"].value_counts()

plt.pie(
    type_counts,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=[0.05, 0],
    shadow=True
)

plt.title("Movies vs TV Shows Distribution")
plt.savefig("visualizations/01_content_type.png", dpi=300, bbox_inches="tight")
plt.close()


# --------------------------------------------------
# 2. TOP 10 COUNTRIES
# --------------------------------------------------

countries = (
    data[data["country"] != "Unknown"]["country"]
    .str.split(", ")
    .explode()
    .str.strip()
)

top_countries = countries.value_counts().head(10)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries by Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("visualizations/02_top_countries.png", dpi=300)
plt.close()


# --------------------------------------------------
# 3. CONTENT RELEASE YEAR TREND
# --------------------------------------------------

release_trend = data["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))

plt.plot(
    release_trend.index,
    release_trend.values,
    marker="o",
    linewidth=2
)

plt.title("Netflix Content Release Year Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xlim(1990, 2021)
plt.tight_layout()

plt.savefig("visualizations/03_release_year_trend.png", dpi=300)
plt.close()


# --------------------------------------------------
# 4. CONTENT RATINGS DISTRIBUTION
# --------------------------------------------------

rating_counts = data["rating"].value_counts().head(12)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=rating_counts.values,
    y=rating_counts.index
)

plt.title("Netflix Content Ratings Distribution")
plt.xlabel("Number of Titles")
plt.ylabel("Rating")
plt.tight_layout()

plt.savefig("visualizations/04_content_ratings.png", dpi=300)
plt.close()


# --------------------------------------------------
# 5. TOP 10 GENRES
# --------------------------------------------------

genres = data["listed_in"].str.split(", ").explode()

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()

plt.savefig("visualizations/05_top_genres.png", dpi=300)
plt.close()


# --------------------------------------------------
# 6. MOVIE DURATION DISTRIBUTION
# --------------------------------------------------

movies = data[data["type"] == "Movie"].copy()

movies["duration_minutes"] = pd.to_numeric(
    movies["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

plt.figure(figsize=(10, 6))

sns.histplot(
    movies["duration_minutes"].dropna(),
    bins=30,
    kde=True
)

plt.title("Movie Duration Distribution")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Movies")
plt.tight_layout()

plt.savefig("visualizations/06_movie_duration.png", dpi=300)
plt.close()


# --------------------------------------------------
# 7. TV SHOW SEASON DISTRIBUTION
# --------------------------------------------------

tv_shows = data[data["type"] == "TV Show"].copy()

tv_shows["seasons"] = pd.to_numeric(
    tv_shows["duration"].str.extract(r"(\d+)")[0],
    errors="coerce"
)

season_counts = tv_shows["seasons"].value_counts().sort_index()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=season_counts.index,
    y=season_counts.values
)

plt.title("TV Shows by Number of Seasons")
plt.xlabel("Number of Seasons")
plt.ylabel("Number of TV Shows")
plt.tight_layout()

plt.savefig("visualizations/07_tv_seasons.png", dpi=300)
plt.close()


# --------------------------------------------------
# 8. CONTENT ADDED TO NETFLIX BY YEAR
# --------------------------------------------------

data["date_added"] = pd.to_datetime(
    data["date_added"],
    errors="coerce"
)

added_year = data["date_added"].dt.year.value_counts().sort_index()

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=added_year.index,
    y=added_year.values,
    marker="o"
)

plt.title("Netflix Content Added by Year")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles")
plt.tight_layout()

plt.savefig("visualizations/08_content_added_trend.png", dpi=300)
plt.close()


# --------------------------------------------------
# 9. CORRELATION HEATMAP
# --------------------------------------------------

correlation_data = data.copy()

correlation_data["date_added_year"] = (
    correlation_data["date_added"].dt.year
)

correlation_data["duration_minutes"] = pd.to_numeric(
    correlation_data.loc[
        correlation_data["type"] == "Movie", "duration"
    ].str.extract(r"(\d+)")[0],
    errors="coerce"
)

correlation_data["seasons"] = pd.to_numeric(
    correlation_data.loc[
        correlation_data["type"] == "TV Show", "duration"
    ].str.extract(r"(\d+)")[0],
    errors="coerce"
)

numeric_data = correlation_data[
    ["release_year", "date_added_year",
     "duration_minutes", "seasons"]
]

correlation_matrix = numeric_data.corr()

plt.figure(figsize=(9, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Netflix Dataset Correlation Heatmap")
plt.tight_layout()

plt.savefig("visualizations/09_correlation_heatmap.png", dpi=300)
plt.close()


# --------------------------------------------------
# COMPLETION
# --------------------------------------------------

print("\nAll 9 visualizations created successfully!")

print("\nSaved files:")

for filename in sorted(os.listdir("visualizations")):
    print(filename)

print("\nVisualization process completed!")


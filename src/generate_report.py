import os
from datetime import datetime

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak,
    HRFlowable,
)

# =====================================================
# PROJECT PATHS AND STUDENT DETAILS
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR, "dataset", "cleaned_netflix_titles.csv"
)
VISUAL_DIR = os.path.join(BASE_DIR, "visualizations")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
OUTPUT_PDF = os.path.join(
    REPORT_DIR, "Netflix_EDA_Analysis_Report.pdf"
)

os.makedirs(REPORT_DIR, exist_ok=True)

STUDENT_NAME = "Archana DV"
DEGREE = "B.E. Computer Science and Engineering (AI & ML)"
COLLEGE = "Rajalakshmi Institute of Technology"
INTERNSHIP = "Thiranex Internship Project"

# =====================================================
# VISUALIZATION FILES
# =====================================================

VISUALIZATIONS = [
    ("01_content_type.png", "4.1 Content Type Distribution"),
    ("02_top_countries.png", "4.2 Top 10 Countries"),
    ("03_release_year_trend.png", "4.3 Release Year Trend"),
    ("04_content_ratings.png", "4.4 Content Ratings Distribution"),
    ("05_top_genres.png", "4.5 Most Popular Genres"),
    ("06_movie_duration.png", "4.6 Movie Duration Analysis"),
    ("07_tv_seasons.png", "4.7 TV Show Seasons Analysis"),
    ("08_content_added_trend.png", "4.8 Content Added Over Time"),
    ("09_correlation_heatmap.png", "4.9 Correlation Heatmap"),
]

# =====================================================
# LOAD DATASET
# =====================================================

print("Loading Netflix dataset...")

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}\n"
        "Check that cleaned_netflix_titles.csv exists in the dataset folder."
    )

df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")
print(f"Dataset loaded successfully: {df.shape}")

# =====================================================
# DATA ANALYSIS
# =====================================================

total_titles = len(df)
total_columns = len(df.columns)
missing_values = int(df.isnull().sum().sum())
duplicate_count = int(df.duplicated().sum())

if "type" in df.columns:
    content_types = (
        df["type"].fillna("").astype(str).str.strip().str.lower()
    )
    movie_count = int(content_types.eq("movie").sum())
    tv_count = int(content_types.eq("tv show").sum())
else:
    content_types = pd.Series(dtype=str)
    movie_count = 0
    tv_count = 0

if "release_year" in df.columns:
    release_years = pd.to_numeric(
        df["release_year"], errors="coerce"
    ).dropna()

    earliest_year = (
        int(release_years.min()) if not release_years.empty else "N/A"
    )
    latest_year = (
        int(release_years.max()) if not release_years.empty else "N/A"
    )
    top_release_year = (
        int(release_years.value_counts().idxmax())
        if not release_years.empty else "N/A"
    )
else:
    release_years = pd.Series(dtype=float)
    earliest_year = latest_year = top_release_year = "N/A"

if "country" in df.columns:
    countries = (
        df["country"].dropna().astype(str)
        .str.split(",").explode().str.strip()
    )
    countries = countries[countries != ""]
    top_countries = countries.value_counts().head(5)
else:
    top_countries = pd.Series(dtype=int)

if "rating" in df.columns:
    ratings = df["rating"].dropna().astype(str)
    top_rating = (
        ratings.value_counts().idxmax() if not ratings.empty else "N/A"
    )
    rating_count = (
        int(ratings.value_counts().max()) if not ratings.empty else 0
    )
else:
    top_rating = "N/A"
    rating_count = 0

if "listed_in" in df.columns:
    genres = (
        df["listed_in"].dropna().astype(str)
        .str.split(",").explode().str.strip()
    )
    genres = genres[genres != ""]
    top_genres = genres.value_counts().head(5)
else:
    top_genres = pd.Series(dtype=int)

avg_duration = "N/A"
max_seasons = "N/A"

if "duration" in df.columns and "type" in df.columns:
    movie_durations = df.loc[
        content_types.eq("movie"), "duration"
    ].astype(str).str.extract(r"(\d+)")[0]

    movie_durations = pd.to_numeric(
        movie_durations, errors="coerce"
    ).dropna()

    if not movie_durations.empty:
        avg_duration = round(float(movie_durations.mean()), 2)

    tv_durations = df.loc[
        content_types.eq("tv show"), "duration"
    ].astype(str).str.extract(r"(\d+)")[0]

    tv_seasons = pd.to_numeric(
        tv_durations, errors="coerce"
    ).dropna()

    if not tv_seasons.empty:
        max_seasons = int(tv_seasons.max())

# =====================================================
# REPORT STYLES
# =====================================================

styles = getSampleStyleSheet()

RED = colors.HexColor("#B20710")
DARK = colors.HexColor("#222222")
GREY = colors.HexColor("#666666")
LIGHT_GREY = colors.HexColor("#F2F2F2")

cover_brand_style = ParagraphStyle(
    "CoverBrand",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=32,
    leading=38,
    alignment=TA_CENTER,
    textColor=RED,
    spaceAfter=18,
)

cover_title_style = ParagraphStyle(
    "CoverTitle",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=20,
    leading=27,
    alignment=TA_CENTER,
    textColor=DARK,
    spaceAfter=12,
)

cover_subtitle_style = ParagraphStyle(
    "CoverSubtitle",
    parent=styles["Normal"],
    fontSize=10,
    leading=16,
    alignment=TA_CENTER,
    textColor=GREY,
)

student_name_style = ParagraphStyle(
    "StudentName",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=15,
    leading=20,
    alignment=TA_CENTER,
    textColor=DARK,
)

section_heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=16,
    leading=21,
    textColor=RED,
    spaceBefore=10,
    spaceAfter=10,
)

subheading_style = ParagraphStyle(
    "Subheading",
    parent=styles["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=11,
    leading=15,
    textColor=DARK,
    spaceBefore=8,
    spaceAfter=6,
)

body_style = ParagraphStyle(
    "Body",
    parent=styles["BodyText"],
    fontName="Helvetica",
    fontSize=9,
    leading=14,
    alignment=TA_LEFT,
    textColor=DARK,
    spaceAfter=8,
)

small_style = ParagraphStyle(
    "Small",
    parent=styles["Normal"],
    fontSize=8,
    leading=12,
    textColor=GREY,
)

chart_caption_style = ParagraphStyle(
    "ChartCaption",
    parent=styles["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=12,
    leading=16,
    alignment=TA_CENTER,
    textColor=DARK,
    spaceAfter=8,
)

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def create_table(data, col_widths, header_color=RED):
    table = Table(data, colWidths=col_widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_color),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, LIGHT_GREY]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def add_page_number(canvas, document):
    canvas.saveState()
    page_width, _ = A4

    canvas.setStrokeColor(colors.HexColor("#DDDDDD"))
    canvas.setLineWidth(0.5)
    canvas.line(45, 36, page_width - 45, 36)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)
    canvas.drawString(
        45, 23, "Netflix Exploratory Data Analysis | Thiranex"
    )
    canvas.drawRightString(
        page_width - 45, 23, f"Page {document.page}"
    )
    canvas.restoreState()


# =====================================================
# CREATE PDF DOCUMENT
# =====================================================

doc = SimpleDocTemplate(
    OUTPUT_PDF,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=48,
    bottomMargin=50,
    title="Netflix Exploratory Data Analysis Report",
    author=STUDENT_NAME,
)

story = []

# =====================================================
# COVER PAGE
# =====================================================

story.append(Spacer(1, 0.65 * inch))
story.append(Paragraph("NETFLIX", cover_brand_style))
story.append(
    HRFlowable(
        width="65%",
        thickness=2,
        color=RED,
        hAlign="CENTER",
    )
)
story.append(Spacer(1, 0.25 * inch))

story.append(
    Paragraph("EXPLORATORY DATA ANALYSIS", cover_title_style)
)
story.append(
    Paragraph(
        "A Comprehensive Analysis of Netflix Movies and TV Shows",
        cover_subtitle_style,
    )
)

story.append(Spacer(1, 0.45 * inch))

project_details = [
    ["PROJECT DETAILS", ""],
    ["Project", "Netflix Content Analysis"],
    ["Domain", "Data Analytics and Visualization"],
    ["Tools", "Python, Pandas, Matplotlib, Seaborn and ReportLab"],
]

story.append(create_table(
    project_details, [115, 330], header_color=DARK
))

story.append(Spacer(1, 0.32 * inch))

student_details = [
    ["STUDENT DETAILS", ""],
    ["Name", STUDENT_NAME],
    ["Programme", DEGREE],
    ["Institution", COLLEGE],
    ["Project", INTERNSHIP],
]

story.append(create_table(
    student_details, [115, 330], header_color=RED
))

story.append(Spacer(1, 0.25 * inch))
story.append(
    Paragraph(
        f"Report Generated: {datetime.now().strftime('%d %B %Y')}",
        cover_subtitle_style,
    )
)
story.append(PageBreak())

# =====================================================
# TABLE OF CONTENTS
# =====================================================

story.append(
    Paragraph("TABLE OF CONTENTS", section_heading_style)
)

contents = [
    "1. Executive Summary",
    "2. Project Objectives",
    "3. Dataset Overview",
    "4. Data Quality Summary",
    "5. Key Analytical Findings",
    "6. Data Visualizations",
    "7. Tools and Technologies Used",
    "8. Conclusion",
]

for item in contents:
    story.append(Paragraph(item, body_style))

story.append(PageBreak())

# =====================================================
# 1. EXECUTIVE SUMMARY
# =====================================================

story.append(
    Paragraph("1. Executive Summary", section_heading_style)
)

summary = f"""
This project presents an Exploratory Data Analysis (EDA) of Netflix's
content catalogue. The analysis focuses on understanding the distribution
of movies and television shows, geographical content distribution,
release-year trends, content ratings, genres and duration patterns.

The dataset contains <b>{total_titles:,} records</b>, including
<b>{movie_count:,} movies</b> and <b>{tv_count:,} TV shows</b>.

Python-based data analysis and visualization techniques were used to
identify patterns and extract meaningful insights from the dataset.
"""

story.append(Paragraph(summary, body_style))

# =====================================================
# 2. PROJECT OBJECTIVES
# =====================================================

story.append(
    Paragraph("2. Project Objectives", section_heading_style)
)

objectives = [
    "Understand the structure and characteristics of the Netflix dataset.",
    "Examine the distribution of movies and TV shows.",
    "Analyze release-year and geographical content patterns.",
    "Explore content ratings and popular genres.",
    "Study movie duration and TV show season distributions.",
    "Present findings through clear data visualizations.",
]

for objective in objectives:
    story.append(Paragraph(f"• {objective}", body_style))

# =====================================================
# 3. DATASET OVERVIEW
# =====================================================

story.append(
    Paragraph("3. Dataset Overview", section_heading_style)
)

overview_data = [
    ["Metric", "Value"],
    ["Total Records", f"{total_titles:,}"],
    ["Movies", f"{movie_count:,}"],
    ["TV Shows", f"{tv_count:,}"],
    ["Dataset Columns", str(total_columns)],
    ["Earliest Release Year", str(earliest_year)],
    ["Latest Release Year", str(latest_year)],
]

story.append(create_table(overview_data, [220, 225]))

story.append(Spacer(1, 10))
story.append(Paragraph("Dataset Columns", subheading_style))
story.append(
    Paragraph(", ".join(map(str, df.columns)), small_style)
)

# =====================================================
# 4. DATA QUALITY SUMMARY
# =====================================================

story.append(
    Paragraph("4. Data Quality Summary", section_heading_style)
)

quality_data = [
    ["Data Quality Measure", "Count"],
    ["Missing Values", f"{missing_values:,}"],
    ["Duplicate Records", f"{duplicate_count:,}"],
]

story.append(create_table(
    quality_data, [280, 165], header_color=DARK
))

story.append(Spacer(1, 8))
story.append(Paragraph(
    "These values describe missing cells and duplicate rows in the cleaned "
    "dataset used for this report.",
    body_style,
))

# =====================================================
# 5. KEY ANALYTICAL FINDINGS
# =====================================================

story.append(
    Paragraph("5. Key Analytical Findings", section_heading_style)
)

findings = [
    f"<b>Content Distribution:</b> The dataset contains "
    f"{movie_count:,} movies and {tv_count:,} TV shows.",
    f"<b>Release Trends:</b> The most common release year is "
    f"{top_release_year}.",
    f"<b>Content Ratings:</b> The most frequent content rating is "
    f"{top_rating}, with {rating_count:,} records.",
    f"<b>Movie Duration:</b> The average movie duration is "
    f"{avg_duration} minutes.",
    f"<b>TV Show Seasons:</b> The maximum number of seasons recorded is "
    f"{max_seasons}.",
]

for finding in findings:
    story.append(Paragraph(f"• {finding}", body_style))

story.append(Paragraph("Top 5 Countries", subheading_style))

country_data = [["Country", "Number of Titles"]]
for country, count in top_countries.items():
    country_data.append([str(country), f"{count:,}"])

if len(country_data) == 1:
    country_data.append(["No data available", "-"])

story.append(create_table(
    country_data, [230, 220], header_color=DARK
))

story.append(Spacer(1, 12))
story.append(Paragraph("Top 5 Genres", subheading_style))

genre_data = [["Genre", "Number of Titles"]]
for genre, count in top_genres.items():
    genre_data.append([str(genre), f"{count:,}"])

if len(genre_data) == 1:
    genre_data.append(["No data available", "-"])

story.append(create_table(
    genre_data, [230, 220], header_color=DARK
))

# =====================================================
# 6. DATA VISUALIZATIONS
# =====================================================

story.append(PageBreak())
story.append(
    Paragraph("6. Data Visualizations", section_heading_style)
)
story.append(Paragraph(
    "The following visualizations represent the major patterns and trends "
    "identified during the Netflix EDA process.",
    body_style,
))

charts_added = 0
missing_charts = []

for index, (filename, caption) in enumerate(VISUALIZATIONS):
    image_path = os.path.join(VISUAL_DIR, filename)

    if not os.path.exists(image_path):
        print(f"WARNING: Visualization not found: {filename}")
        missing_charts.append(filename)
        continue

    # Start each chart on a new page for a clean layout.
    story.append(PageBreak())
    story.append(Paragraph(caption, chart_caption_style))

    img = Image(image_path)

    max_width = 6.3 * inch
    max_height = 5.5 * inch

    scale = min(
        max_width / img.imageWidth,
        max_height / img.imageHeight,
    )

    img.drawWidth = img.imageWidth * scale
    img.drawHeight = img.imageHeight * scale
    img.hAlign = "CENTER"

    story.append(img)
    charts_added += 1

# =====================================================
# 7. TOOLS AND TECHNOLOGIES
# =====================================================

story.append(PageBreak())
story.append(
    Paragraph("7. Tools and Technologies Used", section_heading_style)
)

tools_data = [
    ["Technology", "Purpose"],
    ["Python", "Programming and data analysis"],
    ["Pandas", "Data manipulation and cleaning"],
    ["Matplotlib", "Data visualization"],
    ["Seaborn", "Statistical visualization"],
    ["ReportLab", "PDF report generation"],
]

story.append(create_table(
    tools_data, [150, 295], header_color=RED
))

# =====================================================
# 8. CONCLUSION
# =====================================================

story.append(
    Paragraph("8. Conclusion", section_heading_style)
)

conclusion = f"""
The Netflix Exploratory Data Analysis project examined the platform's
content catalogue using Python-based data analysis techniques.

The analysis identified patterns in content types, release-year
distribution, geographical representation, ratings, genres, movie
duration and television show seasons.

The dataset contains <b>{total_titles:,} titles</b>. The tables and
visualizations make the analytical findings easier to interpret and
communicate. This project demonstrates the practical application of
data inspection, exploratory data analysis, statistical summaries
and data visualization.

Overall, the project provides a foundation for further analysis and
data-driven understanding of streaming platform content.
"""

story.append(Paragraph(conclusion, body_style))
story.append(Spacer(1, 20))
story.append(
    HRFlowable(
        width="45%",
        thickness=1.5,
        color=RED,
        hAlign="CENTER",
    )
)
story.append(Spacer(1, 10))
story.append(
    Paragraph(
        "END OF REPORT",
        ParagraphStyle(
            "EndReport",
            parent=cover_subtitle_style,
            fontName="Helvetica-Bold",
            textColor=RED,
            fontSize=11,
        ),
    )
)

# =====================================================
# GENERATE PDF
# =====================================================

print("\nGenerating upgraded PDF report...")

try:
    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )
except PermissionError as error:
    raise PermissionError(
        "Cannot overwrite the PDF. Close the existing PDF in Chrome, "
        "Edge or Adobe Reader, then run this script again."
    ) from error

print("\n========================================")
print("NETFLIX EDA REPORT GENERATED SUCCESSFULLY")
print("========================================")
print(f"PDF Location: {OUTPUT_PDF}")
print(f"Total Records: {total_titles:,}")
print(f"Dataset Columns: {total_columns}")
print(f"Visualizations Added: {charts_added}/{len(VISUALIZATIONS)}")

if missing_charts:
    print("Missing visualizations:")
    for filename in missing_charts:
        print(f" - {filename}")
else:
    print("All 9 visualizations included.")

print("========================================")

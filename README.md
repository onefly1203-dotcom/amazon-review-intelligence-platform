# Amazon Review Intelligence Platform

A Python and Streamlit web app for turning Amazon review CSV files into product, listing, and competitor insights.

## Project Overview

This project was built for cross-border e-commerce operations learning.

Amazon reviews contain useful customer feedback, but manually reading reviews, counting keywords, comparing competitor feedback, and writing reports can take a lot of time. This tool turns review CSV data into a simple analysis dashboard and downloadable Markdown report.

## Core Features

- Upload own product review CSV
- Upload competitor review CSV
- Validate required CSV columns
- Calculate total reviews and average rating
- Show rating distribution
- Extract top review keywords
- Generate listing title suggestions
- Generate bullet point suggestions
- Compare own product and competitor average ratings
- Generate and download a Markdown comparison report

## Business Value

This project helps e-commerce operators:

- Understand review trends faster
- Find repeated customer concerns
- Compare product performance with competitors
- Turn review data into listing optimization ideas
- Create a simple operation report for review analysis

## Tech Stack

- Python
- pandas
- Streamlit
- Markdown

## Required CSV Format

The uploaded CSV files must include these columns:

```csv
title,content,rating,date
```

Example:

```csv
title,content,rating,date
Size problem,"The bag looks nice, but it is smaller than expected.",2,2024-05-01
```

## How to Run

Open a terminal in the project folder and run:

```powershell
python -m pip install -r requirements.txt
```

Then start the Streamlit app:

```powershell
python -m streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Demo Workflow

1. Upload `data/sample_reviews.csv` as the own product review CSV.
2. Upload `data/competitor_reviews.csv` as the competitor review CSV.
3. Review the dashboard metrics, rating chart, keywords, title suggestions, and bullet point suggestions.
4. Check the competitor comparison result.
5. Preview the Markdown report.
6. Click `Download Markdown report`.
7. Upload `data/bad_reviews_missing_columns.csv` to test error handling.

## Portfolio Screenshots

### Upload Area

![Upload area](assets/screenshots/app_upload_area.png)

### Own Product Analysis

![Own product analysis](assets/screenshots/own_product_analysis.png)

### Listing Suggestions

![Listing suggestions](assets/screenshots/listing_suggestions.png)

### Competitor Analysis

![Competitor analysis](assets/screenshots/competitor_analysis.png)

### Report Preview

![Report preview](assets/screenshots/report_preview.png)

## Project Structure

```text
app.py
main.py
README.md
requirements.txt
INTERVIEW_STORY.md
DEMO_SCRIPT.md
PORTFOLIO_CHECKLIST.md
LEARNING_LOG.md
ROADMAP_40_DAYS.md
data/
  sample_reviews.csv
  competitor_reviews.csv
  bad_reviews_missing_columns.csv
reports/
  sample_report.md
assets/
  screenshots/
src/
  __init__.py
  review_analysis.py
```

## What I Learned

Through this project, I practiced:

- Reading and analyzing CSV data with pandas
- Building a Streamlit web interface
- Splitting analysis logic into modules
- Creating simple review keyword analysis
- Turning data analysis results into operation suggestions
- Generating Markdown reports
- Handling invalid CSV uploads
- Explaining a technical project from a business perspective

## Next Improvements

- Add AI-based pain point analysis
- Compare own and competitor top keywords
- Generate more detailed product optimization suggestions
- Export richer reports with charts
- Add screenshots and a demo video for portfolio display

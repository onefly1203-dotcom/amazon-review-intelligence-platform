# Demo Script

## Demo Goal

Show how the Amazon Review Intelligence Platform turns Amazon review CSV files into review insights, listing suggestions, competitor comparison, and a downloadable report.

## 3-Minute Demo Flow

### 1. Open The App

Say:

```text
This is my Amazon Review Intelligence Platform. It is a Python and Streamlit web app for cross-border e-commerce review analysis.
```

Run:

```powershell
python -m streamlit run app.py
```

### 2. Upload Review Files

Action:

Upload `data/sample_reviews.csv` as the own product review CSV.

Upload `data/competitor_reviews.csv` as the competitor review CSV.

Say:

```text
The app supports uploading my product reviews and competitor reviews separately, so the analysis can compare both sides.
```

### 3. Show Own Product Analysis

Point to:

- Review summary
- Rating distribution
- Top keywords
- Title suggestions
- Bullet point suggestions

Say:

```text
The app calculates basic review metrics, visualizes rating distribution, extracts repeated keywords, and turns the review insights into listing optimization suggestions.
```

### 4. Show Competitor Analysis

Point to:

- Competitor review preview
- Comparison analysis

Say:

```text
After uploading competitor reviews, the app compares my product average rating with the competitor average rating.
```

### 5. Show Report

Point to:

- Report preview
- Download Markdown report button

Say:

```text
The app can generate a Markdown report and download it, so the analysis can be saved and shared.
```

### 6. Show Error Handling

Action:

Upload `outputs/bad_reviews_missing_columns.csv` as the competitor CSV.

Expected result:

```text
Competitor CSV must include title, content, rating, and date columns.
```

Say:

```text
I also added CSV validation. If the file is empty or missing required columns, the app shows a clear error message and stops the analysis.
```

## Closing Sentence

```text
This project helped me practice Python, pandas, Streamlit, CSV validation, report generation, and most importantly, connecting programming skills with real e-commerce operation problems.
```

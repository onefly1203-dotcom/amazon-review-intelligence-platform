# 40-Day Roadmap: Amazon Review Intelligence Platform

## Project Goal

Build an Amazon Review Intelligence Platform for cross-border e-commerce operations.

Final functions:

1. Upload Amazon review CSV.
2. Automatically calculate review statistics.
3. Extract high-frequency words.
4. Use an AI model to analyze customer pain points.
5. Generate product optimization suggestions.
6. Generate listing optimization suggestions.
7. Generate competitor analysis reports.
8. Build a simple web interface for demonstration.

## Learning Rule

Daily time:

1 to 2 hours.

Learning method:

Learn by building. Do not finish Python first and build later.

Every concept must connect to the project.

Every week must have a runnable result.

## Week 1: Python Basics + CSV Foundation

Goal:

Read review data and output basic statistics.

### Day 1

Learning:

- Python file
- Terminal
- Run code

Practice:

- Create `main.py`
- Run first Python command

Result:

```text
Amazon Review Intelligence Platform started
```

### Day 2

Learning:

- Variable
- String
- Number

Practice:

- Store review title, content, and rating in variables

Project use:

Represent one Amazon review.

### Day 3

Learning:

- Dictionary
- List

Practice:

- Use a dictionary to represent one review
- Use a list to represent many reviews

Project use:

Understand the structure of review data.

### Day 4

Learning:

- Function
- Text cleaning

Practice:

- Write `clean_text()`

Project use:

Clean review text before keyword analysis.

### Day 5

Learning:

- CSV file
- Columns and rows

Practice:

- Create `data/sample_reviews.csv`

Project use:

Move review data from Python code to CSV.

### Day 6

Learning:

- pandas
- DataFrame
- `read_csv`

Practice:

- Read `sample_reviews.csv`

Project use:

Load real review data.

### Day 7

Learning:

- Count rows
- Average rating
- Rating distribution

Practice:

- Output total reviews, average rating, and star distribution

Weekly result:

A runnable Python script that reads review CSV and outputs basic statistics.

## Week 2: Review Filtering + Keyword Analysis

Goal:

Classify reviews and extract high-frequency words.

### Day 8

Learning:

- pandas filtering

Practice:

- Filter bad reviews, neutral reviews, and good reviews

Project use:

Find reviews for pain point analysis.

### Day 9

Learning:

- Missing value handling
- Dirty data cleaning

Practice:

- Remove empty content and missing rating rows

Project use:

Make review analysis more reliable.

### Day 10

Learning:

- Split text into words

Practice:

- Extract words from review content

Project use:

Prepare for keyword frequency analysis.

### Day 11

Learning:

- `Counter`
- Word frequency

Practice:

- Count top words in all reviews

Project use:

Find common customer concerns.

### Day 12

Learning:

- Stop words

Practice:

- Remove words like `the`, `is`, `and`, `but`

Project use:

Make keywords more useful for operations.

### Day 13

Learning:

- Basic visualization

Practice:

- Create a rating distribution chart

Project use:

Prepare chart for dashboard.

### Day 14

Learning:

- Code integration

Practice:

- Combine statistics, filtering, and keyword analysis

Weekly result:

A runnable script that outputs review statistics, bad review filtering, and high-frequency keywords.

## Week 3: AI Review Analysis

Goal:

Use AI to summarize customer pain points and operation suggestions.

### Day 15

Learning:

- What an API is

Practice:

- Understand how comments are sent to an AI model

Project use:

Prepare for model calls.

### Day 16

Learning:

- API key
- Environment variable

Practice:

- Store API key safely

Project use:

Avoid writing API key directly in code.

### Day 17

Learning:

- Call an AI model

Practice:

- Send several bad reviews to AI

Project use:

Generate pain point analysis.

### Day 18

Learning:

- Prompt writing

Practice:

- Write a prompt for Amazon operations analysis

Project use:

Make AI output more useful for e-commerce.

### Day 19

Learning:

- Structured AI output

Practice:

- Ask AI to return pain points, causes, and suggestions

Project use:

Prepare report generation.

### Day 20

Learning:

- Cost control

Practice:

- Limit review count sent to AI

Project use:

Reduce API cost.

### Day 21

Learning:

- AI module integration

Practice:

- Generate one pain point summary from CSV

Weekly result:

A runnable script that generates customer pain points and product suggestions with AI.

## Week 4: Streamlit Web Interface

Goal:

Build a web page that can upload CSV and show analysis.

### Day 22

Learning:

- Streamlit basics

Practice:

- Create first web page title

Project use:

Start the web interface.

### Day 23

Learning:

- File upload

Practice:

- Upload review CSV in Streamlit

Project use:

Let users upload Amazon review data.

### Day 24

Learning:

- Data table display

Practice:

- Show uploaded review data

Project use:

Preview CSV content.

### Day 25

Learning:

- Metric cards

Practice:

- Show total reviews and average rating

Project use:

Build dashboard summary.

### Day 26

Learning:

- Chart display

Practice:

- Show rating distribution chart

Project use:

Make review data visible.

### Day 27

Learning:

- Keyword display

Practice:

- Show top keywords on the page

Project use:

Add keyword analysis module.

### Day 28

Learning:

- Web page integration

Practice:

- Build Web v1

Weekly result:

A web interface that supports CSV upload, review statistics, and keyword display.

## Week 5: Listing + Competitor Report

Goal:

Generate useful operation reports.

### Day 29

Learning:

- Code modules

Practice:

- Split code into files under `src/`

Project use:

Make the project easier to maintain.

### Day 30

Learning:

- Listing title optimization

Practice:

- Generate title suggestions from review insights

Project use:

Improve Amazon listing title.

### Day 31

Learning:

- Bullet points optimization

Practice:

- Generate five bullet point suggestions

Project use:

Improve listing conversion.

### Day 32

Learning:

- Competitor review input

Practice:

- Add competitor review CSV

Project use:

Prepare competitor analysis.

### Day 33

Learning:

- Comparison analysis

Practice:

- Compare own product reviews and competitor reviews

Project use:

Find gaps and opportunities.

### Day 34

Learning:

- Markdown report generation

Practice:

- Generate `reports/sample_report.md`

Project use:

Create a readable operation report.

### Day 35

Learning:

- Download function

Practice:

- Download report from web page

Weekly result:

A report system that generates product, listing, and competitor analysis.

## Week 6: Polish + Portfolio

Goal:

Make the project demonstrable and resume-ready.

### Day 36

Learning:

- Error handling

Practice:

- Handle wrong CSV format and empty file

Project use:

Make the tool more stable.

### Day 37

Learning:

- Page layout and user experience

Practice:

- Improve Streamlit page text and layout

Project use:

Make the project easier to demonstrate.

### Day 38

Learning:

- README writing

Practice:

- Write project background, functions, and usage

Project use:

Prepare resume and GitHub display.

### Day 39

Learning:

- Full workflow testing

Practice:

- Test from CSV upload to report download

Project use:

Ensure the demo works.

### Day 40

Learning:

- Interview storytelling

Practice:

- Prepare project introduction

Final result:

A resume-ready Amazon Review Intelligence Platform.

## Recommended Final Project Structure

```text
amazon-review-intelligence/
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── sample_reviews.csv
│   └── competitor_reviews.csv
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── statistics.py
│   ├── keyword_analyzer.py
│   ├── ai_analyzer.py
│   ├── report_generator.py
│   └── config.py
│
├── prompts/
│   ├── pain_points_prompt.txt
│   ├── listing_prompt.txt
│   └── competitor_prompt.txt
│
├── reports/
│   └── sample_report.md
│
└── assets/
    └── screenshots/
```

## Interview Introduction

I built an Amazon Review Intelligence Platform for cross-border e-commerce operations.

The tool supports uploading Amazon review CSV files, automatically calculating review statistics, extracting high-frequency keywords, classifying bad/neutral/good reviews, and using AI to summarize customer pain points and generate product and listing optimization suggestions.

The goal of this project is not just to display data, but to turn customer reviews into actionable operation decisions, such as finding product defects, improving listing selling points, and comparing competitor weaknesses.

## Resume Version

Amazon Review Intelligence Platform

- Built a Python-based Amazon review analysis tool using pandas and Streamlit.
- Supported CSV upload, review count, average rating, star distribution, and bad review filtering.
- Implemented text cleaning and keyword frequency analysis for customer feedback.
- Integrated AI model calls to generate pain point summaries, product optimization suggestions, and listing improvement ideas.
- Generated Markdown reports for competitor and product review analysis.

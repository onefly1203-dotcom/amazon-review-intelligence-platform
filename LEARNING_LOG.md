# Amazon Review Intelligence Platform Learning Log

## Student Goal

I am learning Python as a cross-border e-commerce student.

My goal is not to become a programmer. My goal is to use Python and AI to automate Amazon operation tasks, especially review analysis, product optimization, listing optimization, and competitor research.

## Project

Project name:

Amazon Review Intelligence Platform

Project goal:

Build a simple web-based tool that can upload Amazon review CSV files, analyze review data, extract high-frequency words, call an AI model for pain point analysis, and generate product/listing/competitor suggestions.

## Current Progress

### Day 1

Goal:

Run the first Python file.

Learned:

- What `main.py` is
- How to run Python in VS Code terminal

Result:

Successfully ran:

```powershell
python main.py
```

### Day 2

Goal:

Use variables to store review information.

Learned:

- Variable
- String
- Number

Project connection:

An Amazon review can be split into title, content, and rating.

Example:

```python
review_title = "Size problem"
review_text = "The bag looks nice, but it is smaller than expected."
rating = 2
```

### Day 3

Goal:

Use dictionary and list to represent review data.

Learned:

- Dictionary: one review
- List: many reviews

Key idea:

```python
review = {...}
reviews = [{...}, {...}, {...}]
```

Project connection:

A CSV file is basically many rows of review data.

### Day 4

Goal:

Write the first function.

Learned:

- Function
- `lower()`
- `strip()`

Function:

```python
def clean_text(text):
    return text.lower().strip()
```

Project connection:

Clean review text before keyword analysis and AI analysis.

### Day 5

Goal:

Create a CSV file for review data.

Created:

```text
data/sample_reviews.csv
```

Learned:

- CSV columns
- CSV rows
- Each row is one review

Columns:

```csv
title,content,rating,date
```

### Day 6

Goal:

Read CSV with pandas.

Learned:

```python
import pandas as pd
df = pd.read_csv("data/sample_reviews.csv")
```

Key ideas:

- `pd` means pandas
- `read_csv` means read a CSV file
- `df` means DataFrame, a table-like data object

Result:

Python successfully read the CSV file.

### Day 7

Goal:

Generate basic review statistics.

Learned:

```python
len(df)
df["rating"].mean()
df["rating"].max()
df["rating"].min()
df["rating"].value_counts().sort_index()
```

Result:

The script can output:

- Total reviews
- Average rating
- Highest rating
- Lowest rating
- Rating distribution

### Day 8

Goal:

Filter bad, neutral, and good reviews.

Learned:

```python
bad_reviews = df[df["rating"] <= 2]
neutral_reviews = df[df["rating"] == 3]
good_reviews = df[df["rating"] >= 4]
```

Project connection:

Bad reviews are the main source for user pain point analysis.

### Day 9

Goal:

Clean invalid review data.

Learned:

```python
df = df.dropna(subset=["content", "rating"])
df = df[df["content"].str.strip() != ""]
df["rating"] = df["rating"].astype(int)
```

English roots:

- `dropna` = drop NA = remove missing values
- `subset` = selected columns
- `str` = string
- `strip` = remove spaces from both ends
- `astype` = as type = convert data type
- `int` = integer

Result:

The script can remove empty review content and missing rating rows.

### Day 10

Goal:

Extract words from review content.

Learned:

```python
def extract_words(text):
    cleaned_text = clean_text(text)
    cleaned_text = cleaned_text.replace(".", "")
    cleaned_text = cleaned_text.replace(",", "")
    return cleaned_text.split()
```

Key idea:

Day 10 only turns sentences into word lists.

Example:

```text
The bag looks nice, but it is smaller than expected.
```

becomes:

```python
["the", "bag", "looks", "nice", "but", "it", "is", "smaller", "than", "expected"]
```

Next step:

Day 11 will count high-frequency words.

## Current Files

```text
main.py
data/sample_reviews.csv
LEARNING_LOG.md
```

## Learning Method

For each day:

1. Learn one small concept.
2. Apply it directly to the Amazon review project.
3. Run `python main.py`.
4. Change one small thing by myself.
5. Check whether the output changes.

## Day 11 Preview

Day 11:

Use `Counter` to count high-frequency words from review content.

Expected result:

```text
bag: 3
battery: 2
quality: 2
```

### Day 11

Goal:

Count high-frequency words in all review content.

Learned:

```python
from collections import Counter

word_counts = Counter(all_words)
top_words = word_counts.most_common(5)
```

Key idea:

`Counter` turns a word list into word frequency data.

Example:

```python
["bag", "product", "bag"]
```

becomes:

```python
Counter({"bag": 2, "product": 1})
```

Project use:

The script can now show the top words from all clean reviews.

Next step:

Day 12 will remove stop words like `the`, `is`, `and`, and `but`.

### Day 12

Goal:

Remove stop words from keyword analysis.

Learned:

```python
stop_words = {"the", "is", "and", "but", "for", "to", "it", "this"}

meaningful_words = []

for word in all_words:
    if word not in stop_words:
        meaningful_words.append(word)
```

Key idea:

Useful keywords should be counted after common words are filtered out.

Project use:

The script can show more meaningful high-frequency words from review content.

### Day 13

Goal:

Create a rating distribution chart.

Learned:

```python
import matplotlib.pyplot as plt

rating_distribution.plot(kind="bar")
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Review Count")
plt.tight_layout()
plt.savefig("rating_distribution.png")
plt.close()
```

Key idea:

Visualization turns table data into a chart. Saving the chart avoids opening a new window every time the script runs.

Project use:

The script can save the rating distribution as a bar chart image.

### Day 14

Goal:

Integrate review statistics, review filtering, keyword analysis, and visualization.

Learned:

The script now combines data cleaning, rating statistics, review grouping, keyword analysis, and a rating chart.

Key idea:

Code integration means making separate features work together in one runnable workflow.

Project use:

The project can output review statistics, bad review filtering, and high-frequency keywords in one script.

### Day 15

Goal:

Understand what an API is.

Learned:

API means a program interface for sending a request and receiving a response.

Key idea:

Before calling an AI model, the script must prepare the prompt and review content.

Project use:

The script can now preview the bad review content that will be sent to an AI model.

### Day 16

Goal:

Understand what an API key is.

Learned:

```python
import os

api_key = os.getenv("DEEPSEEK_API_KEY")
```

Key idea:

An API key proves that the program has permission to call an AI service.

Security rule:

Do not write a real API key directly in Python code.

Project use:

The script can check whether the DeepSeek API key exists in the environment.

### Day 17

Goal:

Call an AI model.

Learned:

```python
from openai import OpenAI

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

response = client.chat.completions.create(...)
```

Key idea:

The Python script sends bad review text to DeepSeek and receives an AI analysis result.

Project use:

The script can generate customer pain point analysis from bad reviews.

### Day 18

Goal:

Write a better prompt for Amazon operations analysis.

Learned:

A useful prompt should include role, task, output needs, and business context.

Key idea:

Prompt quality affects whether the AI output is generic or useful for e-commerce operations.

Project use:

The AI output now focuses on customer pain points, product issues, listing suggestions, and priority.

### Day 19

Goal:

Ask AI to return structured output.

Learned:

```text
Pain Point:
- Issue:
- Evidence from reviews:
- Possible cause:
- Suggested action:
- Priority:
```

Key idea:

Structured prompts make AI output easier to reuse in reports.

Project use:

The AI analysis now follows a stable pain point format.

### Day 20

Goal:

Control API cost.

Learned:

```python
ai_review_limit = 3
reviews_for_ai = bad_reviews.head(ai_review_limit)
```

Key idea:

Sending fewer reviews to AI reduces token usage, cost, and waiting time.

Project use:

The script only sends a limited number of bad reviews to AI.

### Day 21

Goal:

Integrate the AI call into a function.

Learned:

```python
def analyze_reviews_with_ai(reviews_for_ai, ai_prompt, api_key):
    ...
    return response.choices[0].message.content
```

Key idea:

The main workflow should prepare data, call a function, and print the result.

Project use:

The DeepSeek API call is now wrapped in `analyze_reviews_with_ai()`.

### Day 22

Goal:

Create the first Streamlit web page title.

Learned:

```python
import streamlit as st

st.title("Amazon Review Intelligence Platform")
st.write("Upload Amazon review CSV and analyze customer feedback.")
```

Key idea:

Streamlit can turn a Python project into a simple web interface.

Project use:

The project now has a first web page in `app.py`.

### Day 23

Goal:

Add CSV file upload to the Streamlit page.

Learned:

```python
uploaded_file = st.file_uploader("Upload review CSV", type="csv")

if uploaded_file is not None:
    st.write("CSV uploaded successfully")
```

Key idea:

`st.file_uploader()` lets the user choose a CSV file from the web page.

Project use:

The web app can now accept an uploaded Amazon review CSV.

### Day 24

Goal:

Read the uploaded CSV and show a preview table.

Learned:

```python
df = pd.read_csv(uploaded_file)
st.dataframe(df.head())
```

Key idea:

The uploaded file can be read by pandas just like a local CSV file.

Project use:

The web app can display the first rows of uploaded review data.

### Day 25

Goal:

Show metric cards on the dashboard.

Learned:

```python
total_reviews = len(df)
average_rating = df["rating"].mean()

col1, col2 = st.columns(2)
col1.metric("Total reviews", total_reviews)
col2.metric("Average rating", round(average_rating, 2))
```

Key idea:

`st.metric()` displays important numbers clearly, and `st.columns()` arranges them side by side.

Project use:

The web app now shows total reviews and average rating.

### Day 26

Goal:

Show the rating distribution chart in Streamlit.

Learned:

```python
rating_distribution = df["rating"].value_counts().sort_index()
st.bar_chart(rating_distribution)
```

Key idea:

Streamlit can create a simple chart directly from pandas data.

Project use:

The web app now shows how many reviews belong to each rating.

### Day 27

Goal:

Show top keywords on the web page.

Learned:

```python
from collections import Counter

word_counts = Counter(all_words)
top_words = word_counts.most_common(10)
```

Key idea:

The keyword logic from the command-line script can also be shown in the web app.

Project use:

The web app now displays top words from review content.

### Day 28

Goal:

Build Web v1 by integrating upload, metrics, chart, keywords, and preview.

Learned:

```python
st.title(...)
st.success(...)
st.subheader(...)
```

Key idea:

Web integration means organizing separate features into a clear page flow.

Project use:

The project now has a Web v1 interface with CSV upload, review statistics, rating chart, keywords, and data preview.

### Day 29

Goal:

Split analysis code into modules under `src/`.

Created:

```text
src/
  __init__.py
  review_analysis.py
```

Learned:

```python
from src.review_analysis import calculate_summary
from src.review_analysis import get_rating_distribution
from src.review_analysis import get_top_words
```

Key idea:

`app.py` should focus on the web page, while `src/review_analysis.py` should focus on data analysis.

Project use:

The project structure is easier to maintain as the app grows.

### Day 30

Goal:

Generate Amazon listing title suggestions from review insights.

Learned:

```python
def generate_title_suggestions(top_words):
    ...
    return [title_1, title_2, title_3]
```

Key idea:

Analysis results can become operation actions, not only dashboard numbers.

Project use:

The web app can now generate simple listing title suggestions from top keywords.

### Day 31

Goal:

Generate Amazon listing bullet point suggestions from review insights.

Learned:

```python
def generate_bullet_point_suggestions(top_words):
    ...
    return [bullet_1, bullet_2, bullet_3, bullet_4, bullet_5]
```

Key idea:

Amazon review keywords can be turned into listing bullet points, not only title ideas.

Project use:

The web app can now generate five simple listing bullet point suggestions from top keywords.

### Day 32

Goal:

Add competitor review CSV input.

Learned:

```python
competitor_uploaded_file = st.file_uploader("Upload competitor review CSV", type="csv")

if competitor_uploaded_file is not None:
    competitor_df = pd.read_csv(competitor_uploaded_file)
```

Key idea:

The web app can hold two uploaded CSV files at the same time: one for my product and one for the competitor product.

Project use:

The web app can now upload and preview competitor review data.

### Day 33

Goal:

Compare my product reviews with competitor reviews.

Learned:

```python
if uploaded_file is not None and competitor_uploaded_file is not None:
    own_total_reviews, own_average_rating = calculate_summary(df)
    competitor_total_reviews, competitor_average_rating = calculate_summary(competitor_df)
```

Key idea:

Comparison analysis needs two DataFrames. The condition with `and` makes sure both CSV files exist before comparison starts.

Project use:

The web app can now compare my average rating with the competitor average rating and show a simple conclusion.

### Day 34

Goal:

Generate a Markdown comparison report.

Learned:

```python
markdown_report = f"""
# Amazon Review Comparison Report

## Review Summary

Own average rating: {round(own_average_rating, 2)}
"""

with open("reports/sample_report.md", "w", encoding="utf-8") as file:
    file.write(markdown_report)
```

Key idea:

An analysis result can be saved as a Markdown report. Text inside triple quotes is written exactly as it appears, so Markdown headings should not have extra spaces before `#`.

Project use:

The web app can now generate and preview `reports/sample_report.md`.

### Day 35

Goal:

Add a download button for the Markdown report.

Learned:

```python
st.download_button(
    label="Download Markdown report",
    data=markdown_report,
    file_name="sample_report.md",
    mime="text/markdown"
)
```

Key idea:

`st.download_button()` lets the user download generated text content directly from the web page.

Project use:

The web app can now generate, preview, save, and download a Markdown comparison report.

### Day 36

Goal:

Add error handling for wrong CSV format and empty files.

Learned:

```python
required_columns = {"title", "content", "rating", "date"}

if df.empty:
    st.error("CSV file is empty.")
    st.stop()

if not required_columns.issubset(df.columns):
    st.error("CSV must include title, content, rating, and date columns.")
    st.stop()
```

Key idea:

Real users may upload empty files or CSV files with missing columns. The app should stop early and show a clear error message before running analysis.

Project use:

The web app can now validate both own product CSV files and competitor CSV files before analysis.

### Day 37

Goal:

Improve Streamlit page layout and user experience.

Learned:

```python
st.subheader("Upload review files")
st.subheader("Own product analysis")
st.subheader("Competitor analysis")
st.subheader("Report")
```

Key idea:

Clear section titles make the web app easier to understand and demonstrate.

Project use:

The web app now has clearer sections for upload, own product analysis, competitor analysis, comparison analysis, and report output.

### Day 38

Goal:

Write a README file for project display.

Created:

```text
README.md
```

Learned:

```markdown
# Amazon Review Intelligence Platform

## Features

## Tech Stack

## How to Run
```

Key idea:

A README explains what the project does, what technologies it uses, how to run it, and why it was built.

Project use:

The project now has a basic README for portfolio, GitHub, and resume display.

### Day 39

Goal:

Test the full workflow from CSV upload to report download.

Tested:

```text
1. Upload own product CSV
2. Upload competitor CSV
3. View review summary and keywords
4. View listing suggestions
5. View competitor comparison
6. Generate Markdown report
7. Download Markdown report
8. Test wrong CSV format
```

Key idea:

Full workflow testing checks both the normal path and the error path.

Project use:

The web app passed the normal report-generation workflow and correctly blocked a competitor CSV with missing columns.

### Day 40

Goal:

Prepare an interview story for the project.

Created:

```text
INTERVIEW_STORY.md
```

Learned:

```text
Background -> Problem -> Solution -> Features -> Business value -> Learning -> Next improvement
```

Key idea:

A project should be explained as a business story, not only as a list of code features.

Project use:

The project now has a 1-minute interview introduction, business value explanation, learning summary, and next improvement plan.

## 40-Day Summary

Result:

The 40-day Amazon Review Intelligence Platform learning project is completed.

Built:

- A Python and Streamlit review analysis web app
- CSV upload for own product and competitor reviews
- Review summary metrics
- Rating distribution chart
- Top keyword extraction
- Listing title and bullet point suggestions
- Competitor rating comparison
- Markdown report generation and download
- CSV format error handling
- README and interview story documents

Next step:

Polish the portfolio version, prepare screenshots, and practice explaining the project in interviews.

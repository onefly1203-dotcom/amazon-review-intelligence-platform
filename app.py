import os
import streamlit as st
import pandas as pd

from src.review_analysis import generate_bullet_point_suggestions
from src.review_analysis import generate_title_suggestions
from src.review_analysis import calculate_summary
from src.review_analysis import get_rating_distribution
from src.review_analysis import get_top_words

st.title("Amazon Review Intelligence Platform")
st.write("Upload Amazon review CSV files and turn customer feedback into listing and competitor insights.")

st.subheader("Upload review files")

uploaded_file = st.file_uploader("Upload own product review CSV", type="csv")
competitor_uploaded_file = st.file_uploader("Upload competitor review CSV", type="csv")

required_columns = {"title", "content", "rating", "date"}

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)


    if df.empty:
        st.error("CSV file is empty.")
        st.stop()

    if not required_columns.issubset(df.columns):
        st.error("CSV must include title, content, rating, and date columns.")
        st.stop()

    st.subheader("Own product analysis")
    st.success("CSV uploaded successfully")

    total_reviews, average_rating = calculate_summary(df)
    st.subheader("Review summary")

    col1, col2 = st.columns(2)
    col1.metric("Total reviews", total_reviews)
    col2.metric("Average rating", round(average_rating, 2))
    rating_distribution = get_rating_distribution(df)
    st.subheader("Rating distribution")
    st.bar_chart(rating_distribution)
    top_words = get_top_words(df)
    title_suggestions = generate_title_suggestions(top_words)
    bullet_point_suggestions = generate_bullet_point_suggestions(top_words)

    st.subheader("Top keywords")
    for word, count in top_words:
        st.write(f"{word}: {count}")
    st.subheader("Title suggestions")

    for title in title_suggestions:
        st.write(title)
    st.subheader("Bullet point suggestions")

    for bullet_point in bullet_point_suggestions:
        st.write(f"- {bullet_point}")
    st.subheader("Preview")
    st.dataframe(df.head())
if competitor_uploaded_file is not None:
    competitor_df = pd.read_csv(competitor_uploaded_file)

    if competitor_df.empty:
        st.error("Competitor CSV file is empty.")
        st.stop()

    if not required_columns.issubset(competitor_df.columns):
        st.error("Competitor CSV must include title, content, rating, and date columns.")
        st.stop()
    st.subheader("Competitor analysis")
    st.success("Competitor CSV uploaded successfully")

    st.subheader("Competitor review preview")
    st.dataframe(competitor_df.head())
if uploaded_file is not None and competitor_uploaded_file is not None:
    st.subheader("Comparison analysis")

    own_total_reviews, own_average_rating = calculate_summary(df)
    competitor_total_reviews, competitor_average_rating = calculate_summary(competitor_df)

    col1, col2 = st.columns(2)
    col1.metric("Own average rating", round(own_average_rating, 2))
    col2.metric("Competitor average rating", round(competitor_average_rating, 2))

    if own_average_rating > competitor_average_rating:
        comparison_result = "Own product has a higher average rating."
    elif own_average_rating < competitor_average_rating:
        comparison_result = "Competitor product has a higher average rating."
    else:
        comparison_result = "Both products have the same average rating."

    st.write(comparison_result)
    markdown_report = f"""
# Amazon Review Comparison Report

## Review Summary

Own average rating: {round(own_average_rating, 2)}

Competitor average rating: {round(competitor_average_rating, 2)}

## Comparison Result

{comparison_result}
"""

    os.makedirs("reports", exist_ok=True)

    with open("reports/sample_report.md", "w", encoding="utf-8") as file:
        file.write(markdown_report)

    st.subheader("Report")
    st.markdown(markdown_report)
    st.success("Report saved to reports/sample_report.md")
    
    st.download_button(
        label="Download Markdown report",
        data=markdown_report,
        file_name="sample_report.md",
        mime="text/markdown"
    )
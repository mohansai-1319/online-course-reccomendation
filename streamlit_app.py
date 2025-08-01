
import streamlit as st
import pandas as pd
import numpy as np

# Load data
@st.cache_data
def load_data():
    return pd.read_excel("online_course_recommendation_v2.xlsx")

df = load_data()

# Title
st.title("🎓 Online Course Recommendation System")

# User input
user_interest = st.text_input("Enter your area of interest (e.g., Python, Data Science, AI):")

# Recommendation logic (simple content-based filtering)
def recommend_courses(interest, df, top_n=5):
    mask = df['course_name'].str.contains(interest, case=False, na=False) | df['course_description'].str.contains(interest, case=False, na=False)
    results = df[mask].sort_values(by='rating', ascending=False).head(top_n)
    return results[['course_name', 'rating', 'platform', 'course_url']]

# Show recommendations
if user_interest:
    recommendations = recommend_courses(user_interest, df)
    if not recommendations.empty:
        st.success("Here are some course recommendations:")
        for idx, row in recommendations.iterrows():
            st.markdown(f"**[{row['course_name']}]({row['course_url']})**")
            st.write(f"⭐ Rating: {row['rating']} | 🏫 Platform: {row['platform']}")
            st.markdown("---")
    else:
        st.warning("No matching courses found. Try another keyword.")

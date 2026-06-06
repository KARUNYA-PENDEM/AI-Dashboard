import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Netflix AI Dashboard", layout="wide")

# Load Dataset
df = pd.read_csv("netflix_titles.csv")

# Data Cleaning
df = df.drop_duplicates()
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")

# Title
st.title("🎬 Netflix AI Dashboard")

# Dataset Overview
st.subheader("Dataset Overview")
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

# KPIs
total_titles = len(df)
movies = len(df[df["type"] == "Movie"])
tv_shows = len(df[df["type"] == "TV Show"])
countries = df["country"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Titles", total_titles)
col2.metric("Movies", movies)
col3.metric("TV Shows", tv_shows)
col4.metric("Countries", countries)

# Filter
st.sidebar.header("Filters")
selected_type = st.sidebar.multiselect(
    "Select Type",
    df["type"].unique(),
    default=df["type"].unique()
)

filtered_df = df[df["type"].isin(selected_type)]

# Chart 1
fig1 = px.pie(filtered_df, names="type", title="Movies vs TV Shows")
st.plotly_chart(fig1)

# Chart 2
year_data = filtered_df["release_year"].value_counts().reset_index()
year_data.columns = ["Year", "Count"]

fig2 = px.line(
    year_data.sort_values("Year"),
    x="Year",
    y="Count",
    title="Release Year Trend"
)

st.plotly_chart(fig2)

# Chart 3
country_data = filtered_df["country"].value_counts().head(10).reset_index()
country_data.columns = ["Country", "Count"]

fig3 = px.bar(
    country_data,
    x="Country",
    y="Count",
    title="Top 10 Countries"
)

st.plotly_chart(fig3)

# Chart 4
rating_data = filtered_df["rating"].value_counts().reset_index()
rating_data.columns = ["Rating", "Count"]

fig4 = px.bar(
    rating_data,
    x="Rating",
    y="Count",
    title="Ratings Distribution"
)

st.plotly_chart(fig4)

# Chart 5
genre_data = filtered_df["listed_in"].value_counts().head(10).reset_index()
genre_data.columns = ["Genre", "Count"]

fig5 = px.bar(
    genre_data,
    x="Genre",
    y="Count",
    title="Top Genres"
)
#Dataset Preview
st.plotly_chart(fig5)
st.subheader("📋 Dataset Preview")
st.dataframe(df.head())
#Missing Value Analysis
st.subheader("🔍 Missing Values Analysis")
st.dataframe(df.isnull().sum())
#Insights Section
st.subheader("💡 Key Insights")

st.write("""
• Movies are more common than TV Shows.
• Netflix content increased significantly after 2015.
• Content is available across many countries.
• A few ratings dominate the platform.
""")
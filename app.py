# app.py - Streamlit App for CORD-19 Data Exploration

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# ============================
# Load and prepare data
# ============================
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df.dropna(subset=["title", "abstract", "publish_time"])
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# ============================
# Streamlit Layout
# ============================
st.title("📊 CORD-19 Data Explorer")
st.write("A simple interactive app to explore COVID-19 research metadata.")

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select publication year range",
    int(df["year"].min()),
    int(df["year"].max()),
    (2020, 2021),
)
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# ============================
# Publications over time
# ============================
st.subheader("Publications by Year")
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# ============================
# Top journals
# ============================
st.subheader("Top Journals")
top_journals = filtered["journal"].value_counts().head(10)
fig, ax = plt.subplots()
top_journals.plot(kind="barh", ax=ax, color="lightgreen")
ax.set_xlabel("Number of Publications")
ax.set_ylabel("Journal")
st.pyplot(fig)

# ============================
# Word Cloud of Titles
# ============================
st.subheader("Word Cloud of Titles")
text = " ".join(filtered["title"].dropna())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

fig, ax = plt.subplots()
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# ============================
# Show sample data
# ============================
st.subheader("Sample of Data")
st.dataframe(filtered[["title", "journal", "publish_time"]].head(20))

# finance_dashboard.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from wordcloud import WordCloud

# =======================
# Streamlit Page Config
# =======================
st.set_page_config(page_title="Finance Dashboard", layout="wide")
st.title("📊 Finance Data Explorer")
st.markdown("Explore sales trends, top products, countries, and segments from the finance dataset.")

# =======================
# Load and Clean Data
# =======================
df = pd.read_csv("finance.csv")
df.columns = df.columns.str.strip()

# Convert Sales to numeric, force errors to NaN then fill with 0
if "Sales" in df.columns:
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce").fillna(0)

# Convert Date to datetime, coerce errors
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Year"] = df["Date"].dt.year

# Fill missing categorical values
for col in ["Country", "Segment", "Product"]:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

# Drop rows with invalid dates (optional)
if "Date" in df.columns:
    df = df.dropna(subset=["Date"])

# =======================
# Sidebar Filters
# =======================
st.sidebar.header("Filters")

# Date range filter
if "Date" in df.columns:
    min_date, max_date = df["Date"].min(), df["Date"].max()
    date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])
else:
    date_range = [None, None]

# Country filter
country_filter = st.sidebar.multiselect(
    "Select Countries", df["Country"].unique(), default=df["Country"].unique()
)

# Segment filter
segment_filter = st.sidebar.multiselect(
    "Select Segments", df["Segment"].unique(), default=df["Segment"].unique()
)

# Apply filters
filtered_df = df.copy()
if "Date" in df.columns and len(date_range) == 2:
    filtered_df = filtered_df[(filtered_df["Date"] >= pd.to_datetime(date_range[0])) &
                              (filtered_df["Date"] <= pd.to_datetime(date_range[1]))]

filtered_df = filtered_df[filtered_df["Country"].isin(country_filter)]
filtered_df = filtered_df[filtered_df["Segment"].isin(segment_filter)]

# =======================
# Data Overview
# =======================
st.subheader("📋 Data Overview")
st.write("**Dataset Dimensions:**", filtered_df.shape)
st.write("**Column Types:**")
st.write(filtered_df.dtypes)
st.write("**Missing Values:**")
st.write(filtered_df.isnull().sum())
st.write("**Basic Statistics:**")
st.write(filtered_df.describe())

# =======================
# KPIs
# =======================
st.subheader("📌 Key Performance Indicators (KPIs)")
total_sales = filtered_df["Sales"].sum()
avg_sales = filtered_df["Sales"].mean()
num_countries = filtered_df["Country"].nunique()
num_products = filtered_df["Product"].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Average Sales", f"${avg_sales:,.2f}")
col3.metric("Unique Countries", num_countries)
col4.metric("Unique Products", num_products)

# =======================
# Visualizations
# =======================

# Sales Over Time
st.subheader("📈 Sales Over Time")
if "Year" in filtered_df.columns:
    sales_over_time = filtered_df.groupby("Year")["Sales"].sum().reset_index()
    fig, ax = plt.subplots()
    sns.lineplot(x="Year", y="Sales", data=sales_over_time, marker="o", ax=ax)
    ax.set_title("Total Sales per Year")
    st.pyplot(fig)

# Top 10 Products by Sales
st.subheader("🏆 Top 10 Products by Sales")
top_products = filtered_df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots()
top_products.plot(kind="bar", ax=ax)
ax.set_ylabel("Sales")
ax.set_title("Top 10 Products")
st.pyplot(fig)

# Word Cloud of Products
st.subheader("☁️ Product Word Cloud")
text = " ".join(filtered_df["Product"].astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Sales by Segment
st.subheader("🏢 Sales Distribution by Segment")
sales_by_segment = filtered_df.groupby("Segment")["Sales"].sum()
fig, ax = plt.subplots()
sales_by_segment.plot(kind="bar", ax=ax)
ax.set_ylabel("Sales")
ax.set_title("Sales by Segment")
st.pyplot(fig)

# Show filtered data sample
st.subheader("🔍 Sample of Filtered Data")
st.dataframe(filtered_df.head(10))

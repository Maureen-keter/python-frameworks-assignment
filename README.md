
---

# Finance Dashboard

## Project Overview

The **Finance Dashboard** is an interactive Streamlit application built to explore, analyze, and visualize financial sales data. Using your `finance.csv` dataset, the app provides insights on sales trends over time, top-performing products, sales by country and segment, and more. The dashboard is designed for **data exploration, visualization, and KPI monitoring**.

---

## Features

1. **Data Loading & Exploration**

   * Loads `finance.csv` into a pandas DataFrame.
   * Displays the dataset shape, column types, missing values, and basic statistics.
   * Prepares the data for analysis by cleaning column names and converting dates to `datetime`.

2. **Data Cleaning & Preparation**

   * Fills missing values in key columns (`Country`, `Segment`, `Product`, `Sales`).
   * Converts the `Date` column to datetime format.
   * Extracts `Year` from the `Date` for time-based analysis.

3. **Key Performance Indicators (KPIs)**

   * Total sales.
   * Average sales.
   * Number of unique countries.
   * Number of unique products.

4. **Interactive Filters**

   * Filter data by **date range**, **country**, and **segment**.
   * Filters dynamically update visualizations and KPIs.

5. **Data Visualizations**

   * **Sales Over Time:** Line chart of total sales by year.
   * **Top Products by Sales:** Bar chart showing the top 10 products.
   * **Product Word Cloud:** Visual representation of frequent products.
   * **Sales by Segment:** Bar chart showing total sales for each segment.
   * **Filtered Data Sample:** View a sample of the dataset after applying filters.

---

## Technologies Used

* **Python 3.10+**
* **Pandas** – Data loading, cleaning, and manipulation.
* **Matplotlib & Seaborn** – Visualizations (line charts, bar charts).
* **WordCloud** – Word cloud generation for product names.
* **Streamlit** – Interactive web application framework.

---

## Setup Instructions

1. **Clone the repository (if applicable)**

```bash
git clone <repository_url>
cd <repository_folder>
```

2. **Install dependencies**

```bash
pip install pandas matplotlib seaborn wordcloud streamlit
```

3. **Place your dataset**
   Ensure your `finance.csv` file is in the same directory as `finance_dashboard.py`.

4. **Run the Streamlit app**

```bash
streamlit run finance_dashboard.py
```

5. **Access the dashboard**
   Open your browser at the URL displayed in the terminal (usually `http://localhost:8501`).

---

## Usage

* Use the **sidebar filters** to select date ranges, countries, or segments.
* View **KPIs** to monitor key metrics at a glance.
* Explore **visualizations** for trends and insights:

  * Sales over time.
  * Top products by sales.
  * Word cloud of products.
  * Sales by segment.
* Scroll down to view a **sample of the filtered dataset**.

---

## Project Structure

```
finance_dashboard/
│
├── finance_dashboard.py    # Main Streamlit app
├── finance.csv             # Dataset
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies (optional)
```

---

## Potential Improvements

* Add **downloadable CSV** of filtered data.
* Add **interactive charts** using Plotly for hover info.
* Include **monthly or quarterly sales analysis**.
* Extend KPIs with additional metrics like profit, discount trends, or top customers.

---

## Notes

* Ensure `finance.csv` has columns: `Date`, `Country`, `Segment`, `Product`, `Sales`.
* All numeric values in the `Sales` column must be properly formatted for analysis.
* Streamlit automatically updates charts and KPIs when filters are applied.

---

## Author

**Maureen Chelangat**


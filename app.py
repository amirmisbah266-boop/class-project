import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Order and Delivery Dashboard", layout="wide")

st.title("Order and Delivery Status Dashboard")
st.write("Analysis of order and delivery performance across cities.")

uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
elif os.path.exists("/content/order_delivery_city.csv"):
    data = pd.read_csv("/content/order_delivery_city.csv")
elif os.path.exists("order_delivery_city.csv"):
    data = pd.read_csv("order_delivery_city.csv")
else:
    st.warning("Please upload order_delivery_city.csv from the sidebar to view the dashboard.")
    st.stop()

# Data cleaning matching notebook steps
data = data.drop_duplicates().fillna("missing")

# Sidebar city filter
st.sidebar.header("Filters")
cities = st.sidebar.multiselect(
    "Select City",
    options=sorted(data["city"].unique()),
    default=sorted(data["city"].unique())
)
filtered_data = data[data["city"].isin(cities)]

# Summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Unique Records", len(filtered_data))
col2.metric("Cities Selected", filtered_data["city"].nunique())
col3.metric("Delivered Orders", int((filtered_data["order_status"] == "Delivered").sum()))

st.divider()

# Visualizations
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Order Status by City")
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    sns.countplot(
        data=filtered_data,
        x="city",
        hue="order_status",
        palette="Set2",
        ax=ax1
    )
    ax1.set_title("Order Status by City")
    ax1.set_xlabel("City")
    ax1.set_ylabel("Count")
    ax1.legend(title="Order Status", bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    st.pyplot(fig1)

with chart_col2:
    st.subheader("Delivery Status")
    status_counts = filtered_data["delivery"].value_counts()
    sns.set_style("whitegrid")
    fig2, ax2 = plt.subplots(figsize=(5, 5))
    ax2.pie(
        status_counts,
        labels=status_counts.index,
        autopct="%2.1f%%",
        startangle=65,
        colors=sns.color_palette("Set2")
    )
    ax2.set_title("Delivery Status")
    st.pyplot(fig2)

st.divider()

st.subheader("Dataset Preview")
st.dataframe(filtered_data, use_container_width=True)

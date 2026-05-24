import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIG

st.set_page_config(
    page_title="Consumer360 Dashboard",
    layout="wide"
)

# TITLE

st.title("Consumer360 Retail Analytics Dashboard")

# LOAD FILES

rfm = pd.read_csv('../output/rfm_output.csv')

products = pd.read_csv('../output/top_products.csv')

country = pd.read_csv('../output/country_sales.csv')

summary = pd.read_csv('../output/business_summary.csv')

# KPI SECTION

st.header("Business KPIs")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Revenue",
        f"${summary['Total Revenue'][0]:,.0f}"
    )

with col2:

    st.metric(
        "Customers",
        f"{summary['Total Customers'][0]}"
    )

with col3:

    st.metric(
        "Orders",
        f"{summary['Total Orders'][0]}"
    )

with col4:

    st.metric(
        "Average Order",
        f"${summary['Average Order Value'][0]:,.2f}"
    )

# CUSTOMER SEGMENTS

st.header("Customer Segments")

segment_counts = (
    rfm['Segment']
    .value_counts()
    .reset_index()
)

segment_counts.columns = [
    'Segment',
    'Count'
]

fig = px.bar(

    segment_counts,

    x='Segment',

    y='Count',

    title='Customer Segments'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# TOP PRODUCTS

st.header("Top Products")

products.columns = [
    'Description',
    'Revenue'
]

fig2 = px.bar(

    products.head(10),

    x='Revenue',

    y='Description',

    orientation='h',

    title='Top Revenue Products'
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# COUNTRY ANALYTICS

st.header("Country Revenue")

country.columns = [
    'Country',
    'Revenue'
]

fig3 = px.bar(

    country.head(10),

    x='Country',

    y='Revenue',

    title='Country Revenue'
)

st.plotly_chart(
    fig3,
    use_container_width=True
)
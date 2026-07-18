import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
import plotly.graph_objects as go

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Amazon  Sales Dashboard",
    page_icon="🛒",
    layout="wide"
)

# -----------------------------
# TITLE
# -----------------------------
st.markdown(
    """
    <h1 style='text-align:center;color:#FF9900;'>
    🛒 Amazon  Sales Analysis Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("amazon.csv")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📊 Dashboard Filters")

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

brand = st.sidebar.multiselect(
    "Select Brand",
    df["Brand"].unique(),
    default=df["Brand"].unique()
)

city = st.sidebar.multiselect(
    "Select City",
    df["City"].unique(),
    default=df["City"].unique()
)

month = st.sidebar.multiselect(
    "Select Month",
    df["Month"].unique(),
    default=df["Month"].unique()
)

filtered_df = df[
    (df["Category"].isin(category)) &
    (df["Brand"].isin(brand)) &
    (df["City"].isin(city)) &
    (df["Month"].isin(month))
]

# -----------------------------
# KPI CARDS
# -----------------------------
total_sales = filtered_df["Sales"].sum()
total_revenue = filtered_df["Revenue"].sum()
avg_rating = round(filtered_df["Rating"].mean(),2)
avg_discount = round(filtered_df["Discount"].mean(),2)
total_products = filtered_df["Product_Name"].nunique()
stock = filtered_df["Stock"].sum()

c1,c2,c3,c4,c5,c6 = st.columns(6)

c1.metric("💰 Revenue",f"₹{total_revenue:,.0f}")
c2.metric("📦 Sales",f"{total_sales:,}")
c3.metric("⭐ Rating",avg_rating)
c4.metric("🎁 Discount",f"{avg_discount}%")
c5.metric("🛍 Products",total_products)
c6.metric("📚 Stock",stock)
st.markdown("""
<style>
[data-testid="metric-container"]{
    background-color:#f8f9fa;
    border:2px solid #ff9900;
    padding:15px;
    border-radius:12px;
    box-shadow:2px 2px 10px rgba(0,0,0,0.2);
}
</style>
""", unsafe_allow_html=True)
st.markdown("---")

# -----------------------------
# DATA PREVIEW
# -----------------------------
st.subheader("📋 Dataset Preview")

st.dataframe(filtered_df)

st.markdown("---")

# -----------------------------
# SEARCH PRODUCT
# -----------------------------
search = st.text_input("🔍 Search Product")

if search:
    result = filtered_df[
        filtered_df["Product_Name"].str.contains(search,case=False)
    ]

    st.dataframe(result)

st.markdown("---")
# ==========================================
# PART 2 - INTERACTIVE CHARTS
# ==========================================

st.subheader("📈 Sales Analysis")

col1, col2 = st.columns(2)

# 1. Category Wise Sales
with col1:
    category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()

    fig = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Category Wise Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

# 2. Brand Wise Revenue
with col2:

    brand_revenue = filtered_df.groupby("Brand")["Revenue"].sum().reset_index()

    fig = px.pie(
        brand_revenue,
        values="Revenue",
        names="Brand",
        title="Brand Wise Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

col3, col4 = st.columns(2)

# 3. Monthly Sales Trend
with col3:

    monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reset_index()

    month_order = [
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ]

    monthly_sales["Month"] = pd.Categorical(
        monthly_sales["Month"],
        categories=month_order,
        ordered=True
    )

    monthly_sales = monthly_sales.sort_values("Month")

    fig = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

# 4. Top 10 Products
with col4:

    top_products = (
        filtered_df.groupby("Product_Name")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_products,
        x="Revenue",
        y="Product_Name",
        orientation="h",
        color="Revenue",
        title="Top 10 Revenue Products"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
# ==========================================
# PART 3 - ADVANCED VISUALIZATIONS
# ==========================================

st.subheader("📊 Advanced Analysis")

col1, col2 = st.columns(2)

# 1. Sales Distribution
with col1:

    fig = px.histogram(
        filtered_df,
        x="Sales",
        nbins=30,
        title="Sales Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

# 2. Discount vs Revenue
with col2:

    fig = px.scatter(
        filtered_df,
        x="Discount",
        y="Revenue",
        color="Category",
        size="Sales",
        hover_data=["Product_Name"],
        title="Discount vs Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

col3, col4 = st.columns(2)

# 3. Category Profit Distribution
with col3:

    fig = px.box(
        filtered_df,
        x="Category",
        y="Revenue",
        color="Category",
        title="Revenue Distribution by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

# 4. City Wise Revenue
with col4:

    city_sales = (
        filtered_df.groupby("City")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        city_sales,
        x="Revenue",
        y="City",
        orientation="h",
        color="Revenue",
        title="Top 10 Cities by Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

col5, col6 = st.columns(2)

# 5. Average Rating by Category
with col5:

    rating = (
        filtered_df.groupby("Category")["Rating"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        rating,
        x="Category",
        y="Rating",
        color="Rating",
        title="Average Rating by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

# 6. Discount Distribution
with col6:

    fig = px.violin(
        filtered_df,
        y="Discount",
        color="Category",
        box=True,
        points="all",
        title="Discount Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("---")
st.subheader("🔥 Correlation Heatmap")

corr = filtered_df[
    ["Price", "Discount", "Rating", "Reviews", "Stock", "Sales", "Revenue"]
].corr()

fig = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu_r",
    title="Correlation Heatmap"
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("🌳 Category → Brand Treemap")

fig = px.treemap(
    filtered_df,
    path=["Category", "Brand", "Product_Name"],
    values="Revenue",
    color="Revenue",
    color_continuous_scale="Blues",
    title="Revenue Contribution"
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("🫧 Bubble Chart")

fig = px.scatter(
    filtered_df,
    x="Price",
    y="Sales",
    size="Revenue",
    color="Category",
    hover_name="Product_Name",
    title="Price vs Sales",
    size_max=40
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("📊 Revenue Distribution")

fig = px.histogram(
    filtered_df,
    x="Revenue",
    nbins=30,
    color="Category",
    title="Revenue Distribution"
)

st.plotly_chart(fig, use_container_width=True)
# ==========================================
# PART 4 - PROFESSIONAL FEATURES
# ==========================================

st.subheader("📌 Dashboard Insights")
st.success("📊 AI Generated Insights")

col1, col2 = st.columns(2)

with col1:
    st.info(f"🏆 Top Selling Product: {filtered_df.groupby('Product_Name')['Sales'].sum().idxmax()}")

    st.info(f"💰 Highest Revenue Category: {filtered_df.groupby('Category')['Revenue'].sum().idxmax()}")

    st.info(f"⭐ Best Rated Brand: {filtered_df.groupby('Brand')['Rating'].mean().idxmax()}")

with col2:
    st.warning(f"🔥 Average Discount: {filtered_df['Discount'].mean():.2f}%")

    st.warning(f"📦 Total Stock: {filtered_df['Stock'].sum():,}")

    st.warning(f"💵 Total Revenue: ₹{filtered_df['Revenue'].sum():,.0f}")
# -------------------------------
# DATE FILTER (Optional)
# -------------------------------
if "Date" in filtered_df.columns:

    filtered_df["Date"] = pd.to_datetime(filtered_df["Date"])

    min_date = filtered_df["Date"].min()
    max_date = filtered_df["Date"].max()

    start_date, end_date = st.date_input(
        "📅 Select Date Range",
        [min_date, max_date]
    )

    filtered_df = filtered_df[
        (filtered_df["Date"] >= pd.to_datetime(start_date)) &
        (filtered_df["Date"] <= pd.to_datetime(end_date))
    ]

st.markdown("---")

# -------------------------------
# DOWNLOAD FILTERED DATA
# -------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

st.markdown("---")

# -------------------------------
# DATA PREVIEW
# -------------------------------

st.subheader("📄 Filtered Dataset")

st.dataframe(filtered_df, use_container_width=True)

st.markdown("---")

# -------------------------------
# SUMMARY STATISTICS
# -------------------------------

st.subheader("📊 Summary Statistics")

numeric_df = filtered_df.select_dtypes(include="number")

st.dataframe(
    numeric_df.describe(),
    use_container_width=True
)

st.markdown("---")

# -------------------------------
# MISSING VALUES
# -------------------------------

st.subheader("🧹 Missing Values")

missing = filtered_df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing Values"]

st.dataframe(missing, use_container_width=True)

st.markdown("---")

# -------------------------------
# CORRELATION MATRIX
# -------------------------------

if len(numeric_df.columns) > 1:

    corr = numeric_df.corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="Viridis",
        title="Correlation Heatmap"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# -------------------------------
# TOP RECORDS
# -------------------------------

st.subheader("🏆 Top 10 Highest Revenue Products")

if "Revenue" in filtered_df.columns:

    top = (
        filtered_df.sort_values(
            by="Revenue",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(top, use_container_width=True)

    # ==========================================
# PART 5 - FINAL TOUCHES
# ==========================================
st.markdown("---")

st.markdown(
    """
    <center>
    <h4>🚀 Amazon  Sales Dashboard</h4>
    <p>Developed using Python • Streamlit • Pandas • Plotly</p>
    </center>
    """,
    unsafe_allow_html=True
)
st.markdown("---")

# ==========================
# KEY INSIGHTS
# ==========================

st.subheader("💡 Key Insights")

col1, col2 = st.columns(2)

with col1:

    if "Revenue" in filtered_df.columns:

        top_category = (
            filtered_df.groupby("Category")["Revenue"]
            .sum()
            .idxmax()
        )

        st.success(f"🏆 Highest Revenue Category : {top_category}")

    if "City" in filtered_df.columns:

        top_city = (
            filtered_df.groupby("City")["Revenue"]
            .sum()
            .idxmax()
        )

        st.success(f"🌍 Best Performing City : {top_city}")

with col2:

    if "Brand" in filtered_df.columns:

        top_brand = (
            filtered_df.groupby("Brand")["Revenue"]
            .sum()
            .idxmax()
        )

        st.info(f"⭐ Top Brand : {top_brand}")

    if "Product_Name" in filtered_df.columns:

        best_product = (
            filtered_df.groupby("Product_Name")["Revenue"]
            .sum()
            .idxmax()
        )

        st.info(f"🥇 Best Selling Product : {best_product}")

st.markdown("---")

# ==========================
# DATASET INFORMATION
# ==========================

st.subheader("📋 Dataset Information")

info = pd.DataFrame({
    "Property": [
        "Rows",
        "Columns",
        "Numeric Columns",
        "Categorical Columns",
        "Missing Values"
    ],
    "Value": [
        filtered_df.shape[0],
        filtered_df.shape[1],
        len(filtered_df.select_dtypes(include="number").columns),
        len(filtered_df.select_dtypes(include="object").columns),
        filtered_df.isnull().sum().sum()
    ]
})

st.dataframe(info, use_container_width=True)

st.markdown("---")

# ==========================
# FOOTER
# ==========================

st.markdown(
    """
    <hr>
    <center>
        <h4>📊 Sales Dashboard</h4>
        <p>Developed using ❤️ Python | Pandas | Plotly | Streamlit</p>
        <p>© 2026 All Rights Reserved</p>
    </center>
    """,
    unsafe_allow_html=True
)
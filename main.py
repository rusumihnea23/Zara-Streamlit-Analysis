import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Zara Strategic Expansion", layout="wide")

st.title("👗 Zara Retail Performance Dashboard")

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("📂 Upload your Zara dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    try:
        # Load dataset
        df = pd.read_csv(uploaded_file, sep=';')

        # ---------------- CLEANING ----------------
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        # ---------------- VALIDATION ----------------
        required_cols = ['price', 'sales_volume']
        if not all(col in df.columns for col in required_cols):
            st.error("❌ CSV must contain 'price' and 'sales_volume' columns")
            st.stop()

        # ---------------- FEATURE ENGINEERING ----------------
        df['revenue'] = df['price'] * df['sales_volume']

        st.success("✅ Data loaded and processed successfully!")

        # ---------------- SIDEBAR FILTERS ----------------
        st.sidebar.header("🔎 Filters")

        if 'category' in df.columns:
            category_filter = st.sidebar.multiselect(
                "Select Category",
                options=df['category'].unique(),
                default=df['category'].unique()
            )
            df = df[df['category'].isin(category_filter)]

        if 'price' in df.columns:
            min_price, max_price = st.sidebar.slider(
                "Price Range",
                float(df['price'].min()),
                float(df['price'].max()),
                (float(df['price'].min()), float(df['price'].max()))
            )
            df = df[(df['price'] >= min_price) & (df['price'] <= max_price)]

        # ---------------- KPIs ----------------
        st.subheader("📈 Key Performance Indicators")

        col1, col2, col3 = st.columns(3)

        total_rev = df['revenue'].sum()
        total_vol = df['sales_volume'].sum()
        avg_price = df['price'].mean()

        col1.metric("Total Revenue", f"${total_rev/1e6:.2f}M")
        col2.metric("Total Sales Volume", f"{int(total_vol):,} units")
        col3.metric("Average Price", f"${avg_price:.2f}")

    

        # ---------------- CHARTS ----------------
      

        col1, col2 = st.columns(2)

        # Revenue by Category
        if 'category' in df.columns:
            revenue_by_cat = df.groupby('category')['revenue'].sum()

            fig1, ax1 = plt.subplots()
            revenue_by_cat.plot(kind='bar', ax=ax1)
            ax1.set_title("Revenue by Category")
            ax1.set_ylabel("Revenue")

            col1.pyplot(fig1)

        # Top Products
        if 'product_name' in df.columns:
            top_products = df.groupby('product_name')['revenue'].sum().nlargest(10)

            fig2, ax2 = plt.subplots()
            top_products.plot(kind='barh', ax=ax2)
            ax2.set_title("Top 10 Products by Revenue")

            col2.pyplot(fig2)

        st.divider()

        # ---------------- DATA PREVIEW ----------------
        st.subheader("📄 Dataset Preview")
        st.dataframe(df.head(20), use_container_width=True)

    except Exception as e:
        st.error(f"❌ Error loading data: {e}")

else:
    st.info("👆 Please upload a CSV file to begin.")
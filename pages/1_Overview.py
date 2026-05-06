import streamlit as st

st.set_page_config(page_title="Overview & Metrics", layout="wide")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df']
    st.title("📊 Zara Performance Overview")

    # SECTION 1: TOP KPI CARDS
    st.markdown("### Executive Summary")
    col1, col2, col3, col4 = st.columns(4)
    
    total_rev = df['Revenue'].sum()
    avg_price = df['price'].mean()
    total_sales = df['Sales Volume'].sum()
    total_items = len(df)

    col1.metric("Total Revenue", f"${total_rev:,.0f}")
    col2.metric("Avg Unit Price", f"${avg_price:.2f}")
    col3.metric("Total Volume", f"{total_sales:,}")
    col4.metric("Unique SKUs", total_items)

    st.divider()

    # SECTION 2: BAR CHARTS & DISTRIBUTION
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Inventory by Section")
        # Horizontal bar chart for department count
        dept_counts = df['section'].value_counts()
        st.bar_chart(dept_counts, color="#FF4B4B")
        st.caption("Distribution of products across Man, Woman, and Kids sections.")

    with col_right:
        st.subheader("Promotion vs Regular Stock")
        # Count of items on promotion
        promo_counts = df['Promotion'].value_counts()
        st.bar_chart(promo_counts, color="#29b5e8")
        st.caption("Comparison of items currently on sale versus regular priced items.")

    st.divider()

    # SECTION 3: REVENUE ANALYSIS
    st.subheader("Revenue Contribution by Category")
    # Grouping data for a more complex visualization
    rev_by_cat = df.groupby('terms')['Revenue'].sum().sort_values(ascending=False).head(10)
    st.area_chart(rev_by_cat)
    st.caption("Top 10 product categories (terms) based on total revenue generated.")

    # SECTION 4: DATA PREVIEW TABS
    st.subheader("Operational Deep-Dive")
    tab1, tab2 = st.tabs(["Top Performing Items", "Seasonal Status"])
    
    with tab1:
        top_items = df.nlargest(10, 'Revenue')[['name', 'section', 'price', 'Sales Volume', 'Revenue']]
        st.table(top_items)
        
    with tab2:
        seasonal_dist = df['Seasonal'].value_counts()
        st.write("Is the inventory currently seasonal?")
        st.dataframe(seasonal_dist)
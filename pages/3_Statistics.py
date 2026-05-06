import streamlit as st
import pandas as pd

st.set_page_config(page_title="Statistical Analysis", layout="wide")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df']
    st.title("📈 Statistical Grouping & Aggregation")

    st.markdown("""
    This facility focuses on **Pandas aggregation methods**. We group the data by categorical 
    variables to calculate key financial metrics across different business segments.
    """)

    # User selection for grouping
    group_options = {
        'Section (Gender)': 'section',
        'Promotion Status': 'Promotion',
        'Seasonal Items': 'Seasonal',
        'Product Category': 'terms'
    }
    
    selection = st.selectbox("Select a dimension to group by:", list(group_options.keys()))
    target_column = group_options[selection]

    # PERFORMING THE AGGREGATION (The "Pandas Facility")
    # We use .groupby() and .agg() to calculate multiple stats at once
    stats_df = df.groupby(target_column).agg({
        'price': ['mean', 'min', 'max'],
        'Sales Volume': 'sum',
        'Revenue': 'sum'
    })

    # Flatten the multi-index columns for cleaner display
    stats_df.columns = [
        'Avg Price', 'Min Price', 'Max Price', 
        'Total Sales Volume', 'Total Revenue'
    ]
    stats_df = stats_df.reset_index()

    # DISPLAY RESULTS
    st.subheader(f"Aggregated Performance: {selection}")
    st.dataframe(stats_df.style.format({
        'Avg Price': '${:.2f}',
        'Min Price': '${:.2f}',
        'Max Price': '${:.2f}',
        'Total Sales Volume': '{:,}',
        'Total Revenue': '${:,.2f}'
    }), use_container_width=True)

    # Adding an Economic Insight based on the math
    top_performer = stats_df.loc[stats_df['Total Revenue'].idxmax()]
    
    st.info(f"""
    **Economic Interpretation:** The **{top_performer[target_column]}** segment is currently the market leader, 
    generating a total revenue of **${top_performer['Total Revenue']:,.2f}**. 
    For strategic expansion, this segment should be prioritized as it demonstrates 
    the highest consumer demand and financial contribution.
    """)
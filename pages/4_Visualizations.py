import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns # Seaborn makes matplotlib look even better

st.set_page_config(page_title="Visual Analytics", layout="wide")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df']
    st.title("🎨 Advanced Visual Analytics (Matplotlib)")

    st.markdown("""
    In this section, we use the **Matplotlib** and **Seaborn** libraries to create 
    static, high-quality plots for deep-dive economic analysis.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Price vs. Sales Volume Correlation")
        # Problem: Does a higher price significantly reduce sales?
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        sns.scatterplot(data=df, x='price', y='Sales Volume', hue='section', style='Promotion', ax=ax1)
        ax1.set_title("Correlation Analysis: Price vs Volume")
        ax1.set_xlabel("Price (USD)")
        ax1.set_ylabel("Sales Volume")
        st.pyplot(fig1)
        st.caption("Scatter plot showing how different departments and promotions affect price elasticity.")

    with col2:
        st.subheader("Price Distribution by Section")
        # Problem: What is the price 'sweet spot' for each gender/category?
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        sns.violinplot(data=df, x='section', y='price', palette="muted", ax=ax2)
        ax2.set_title("Price Density (Violin Plot)")
        ax2.set_xlabel("Section")
        ax2.set_ylabel("Price")
        st.pyplot(fig2)
        st.caption("Violin plot showing the probability density of prices across Zara departments.")

    st.divider()

    # 3rd Visualization: Heatmap of numerical correlations
    st.subheader("Numerical Feature Correlation Matrix")
    fig3, ax3 = plt.subplots(figsize=(8, 4))
    # Selecting only numeric columns for correlation
    numeric_df = df[['price', 'Sales Volume', 'Revenue']].corr()
    sns.heatmap(numeric_df, annot=True, cmap='coolwarm', fmt=".2f", ax=ax3)
    st.pyplot(fig3)
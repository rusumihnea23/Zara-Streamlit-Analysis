import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

st.set_page_config(page_title="Product Clustering", layout="wide")

# We need the scaled data from the previous page
if 'df_ml' not in st.session_state:
    st.warning("⚠️ Please complete the Preprocessing (Encoding & Scaling) page first!")
else:
    df_ml = st.session_state['df_ml']
    # We also need the original df for the product names
    df_orig = st.session_state['df']
    
    st.title("🤖 Machine Learning: Product Clustering")
    st.markdown("""
    Using the **K-Means algorithm**, we automatically group Zara products into clusters 
    based on their scaled Price and Sales Volume.
    """)

    # 1. Sidebar configuration for K
    st.sidebar.header("Cluster Settings")
    k_value = st.sidebar.slider("Select Number of Clusters (K):", 2, 6, 3)

    # 2. RUN K-MEANS
    # We cluster based on the scaled price and scaled sales volume
    X = df_ml[['price_scaled', 'Sales_Volume_scaled']]
    model = KMeans(n_clusters=k_value, random_state=42, n_init=10)
    df_orig['Cluster'] = model.fit_predict(X)

    # 3. VISUALIZE CLUSTERS
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader(f"Product Segments (K={k_value})")
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.scatterplot(
            data=df_orig, 
            x='price', 
            y='Sales Volume', 
            hue='Cluster', 
            palette='viridis', 
            s=100, 
            ax=ax
        )
        ax.set_title("Clusters discovered by Scikit-Learn")
        st.pyplot(fig)

    with col2:
        st.subheader("Cluster Profiles")
        cluster_means = df_orig.groupby('Cluster')[['price', 'Sales Volume', 'Revenue']].mean()
        st.dataframe(cluster_means.style.format("${:,.2f}"))
        st.info("The algorithm groups items by statistical similarity.")

    st.divider()

    # 4. SHOW SPECIFIC ITEMS IN CLUSTERS
    st.subheader("Explore Items by Cluster")
    selected_cluster = st.selectbox("Select a Cluster to view items:", range(k_value))
    cluster_items = df_orig[df_orig['Cluster'] == selected_cluster][['name', 'price', 'Sales Volume', 'section']]
    st.dataframe(cluster_items, use_container_width=True)
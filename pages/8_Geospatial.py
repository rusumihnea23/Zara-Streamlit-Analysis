import streamlit as st
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(page_title="Geospatial Intelligence", layout="wide")

st.title("🌍 Geospatial Intelligence: European Presence")

st.markdown("""
This final facility uses **GeoPandas** to visualize the geographic distribution of 
Zara stores across Europe. This is critical for identifying 'cold spots' for expansion.
""")

# 1. Create store data
data = {
    'Country': ['Spain', 'France', 'Italy', 'Germany', 'Portugal', 'Poland', 'Romania', 'Greece', 'United Kingdom'],
    'Store_Count': [547, 145, 134, 75, 70, 45, 28, 40, 68]
}
store_df = pd.DataFrame(data)

try:
    # 2. FIX: Load map from a remote URL instead of the deprecated local dataset
    url = "https://raw.githubusercontent.com/datasets/geo-boundaries-world-110m/master/countries.geojson"
    world = gpd.read_file(url)
    
    # 3. Filter for Europe
  
    europe = world[world['continent'] == 'Europe']
    
    # 4. Merge the store data
    europe_stats = europe.merge(store_df, left_on='name', right_on='Country', how='left')
    europe_stats['Store_Count'] = europe_stats['Store_Count'].fillna(0)

    # 5. Plotting
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Base map
    europe.plot(ax=ax, color='#f2f2f2', edgecolor="#5ee0f7")
    
    # Choropleth
    europe_stats.plot(
        column='Store_Count', 
        ax=ax, 
        legend=True, 
        cmap='OrRd',
        legend_kwds={'label': "Number of Zara Stores", 'orientation': "horizontal"},
    )
    
    # Focus on Europe coordinates
    ax.set_xlim([-15, 35])
    ax.set_ylim([33, 70])
    ax.axis('off') 
    
    st.pyplot(fig)

    st.subheader("Regional Store Summary")
    st.dataframe(store_df.sort_values(by='Store_Count', ascending=False), hide_index=True, use_container_width=True)

except Exception as e:
    st.error(f"Error: {e}")
    st.info("Check if your internet connection is active to download the map boundaries.")
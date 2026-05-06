import streamlit as st
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

st.set_page_config(page_title="Data Preprocessing", layout="wide")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df'].copy()
    st.title("⚙️ Encoding & Scaling Methods")

    st.markdown("""
    Before applying Machine Learning (Clustering or Regression), we must transform 
    the data into a format that mathematical models can process.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("1. Label Encoding")
        st.write("Transforming categorical text into numerical labels.")
        
        # We will encode 'section' and 'Promotion'
        le = LabelEncoder()
        df['section_encoded'] = le.fit_transform(df['section'])
        df['promo_encoded'] = le.fit_transform(df['Promotion'])
        
        st.dataframe(df[['section', 'section_encoded', 'Promotion', 'promo_encoded']].head(10))
        st.caption("Example: MAN = 0, WOMAN = 1, etc.")

    with col2:
        st.subheader("2. Feature Scaling (Standardization)")
        st.write("Rescaling 'price' and 'Sales Volume' to a mean of 0 and variance of 1.")
        
        scaler = StandardScaler()
        # We scale price and Sales Volume
        scaled_data = scaler.fit_transform(df[['price', 'Sales Volume']])
        df_scaled = pd.DataFrame(scaled_data, columns=['price_scaled', 'Sales_Volume_scaled'])
        
        st.dataframe(df_scaled.head(10))
        st.caption("Notice how the values are now centered around 0.")

    st.divider()
    
    # Show the final prepared dataset
    st.subheader("Final Processed Dataset (Ready for ML)")
    final_df = pd.concat([df[['name', 'section_encoded', 'promo_encoded']], df_scaled], axis=1)
    st.dataframe(final_df.head(15))
    
    # Save this to session state for the next machine learning pages
    st.session_state['df_ml'] = final_df
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Integrity")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df']
    st.title("🛠️ Data Cleaning & Outliers")

    tab1, tab2 = st.tabs(["Missing Values", "Extreme Values"])

    with tab1:
        st.subheader("Analysis of Missing Data")
        missing = df.isnull().sum()
        st.write(missing[missing > 0] if missing.sum() > 0 else "No missing values found!")

    with tab2:
        st.subheader("Outlier Detection (Tukey's Fences)")
        
        # FIXED: Using lowercase 'price' and 'Sales Volume' to match your CSV
        col_to_check = st.selectbox("Select Column to Analyze:", ["price", "Sales Volume"])
        
        if col_to_check in df.columns:
            Q1 = df[col_to_check].quantile(0.25)
            Q3 = df[col_to_check].quantile(0.75)
            IQR = Q3 - Q1
            upper = Q3 + 1.5 * IQR
            lower = Q1 - 1.5 * IQR

            outliers = df[(df[col_to_check] < lower) | (df[col_to_check] > upper)]
            
            c1, c2 = st.columns(2)
            c1.metric("Outlier Count", len(outliers))
            c2.metric("Upper Boundary", f"{upper:.2f}")

            st.write(f"Showing detected outliers for **{col_to_check}**:")
            st.dataframe(outliers)
            
            # Visualization
            fig, ax = plt.subplots()
            ax.boxplot(df[col_to_check].dropna(), vert=False)
            ax.set_title(f"Distribution of {col_to_check}")
            st.pyplot(fig)
import streamlit as st
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

st.set_page_config(page_title="Predictive Modeling", layout="wide")

if 'df' not in st.session_state:
    st.warning("⚠️ Please go to the Home page first to initialize the data.")
else:
    df = st.session_state['df'].copy()
    st.title("🔢 Predictive Modeling (Multiple Regression)")

    st.markdown("""
    In this section, we use the **statsmodels** library to understand which factors 
    statistically drive **Revenue**. This helps in predicting the success of 
    future product launches.
    """)

    # 1. PREPARING DATA FOR STATSMODELS
    # We need to ensure all variables are numeric
    df['is_promotion'] = df['Promotion'].apply(lambda x: 1 if x == 'Yes' else 0)
    
    # We create a simple model: Revenue ~ Price + Promotion
    # Y is the target (what we want to predict)
    y = df['Revenue']
    
    # X are the features (predictors)
    X = df[['price', 'is_promotion', 'Sales Volume']]
    
    # Statsmodels requires a constant (intercept) to be added explicitly
    X = sm.add_constant(X)

    # 2. RUNNING THE MODEL (Ordinary Least Squares)
    model = sm.OLS(y, X).fit()

    # 3. DISPLAYING RESULTS
    st.subheader("Regression Analysis Summary")
    st.text(str(model.summary()))

    st.divider()

    # 4. VISUALIZING PREDICTIONS
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Actual vs. Predicted Revenue")
        df['Predictions'] = model.predict(X)
        fig, ax = plt.subplots()
        ax.scatter(df['Revenue'], df['Predictions'], alpha=0.5)
        ax.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', lw=2)
        ax.set_xlabel('Actual Revenue')
        ax.set_ylabel('Predicted Revenue')
        st.pyplot(fig)

    with col2:
        st.subheader("Economic Coefficients")
        # Extracting coefficients for a clearer table
        params = model.params.to_frame(name="Coefficient")
        st.table(params)
        st.info("A positive coefficient means that as this variable increases, Revenue tends to increase.")
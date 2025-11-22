import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Dejavu - Maintenance Prediction", page_icon="🔮")

# Header with smaller subheader
st.title("🔮 Dejavu - Maintenance Prediction")
st.markdown(
    "<h4 style='color:gray;'>With this model, we predict in how many days the next maintenance for each vehicle will occur.</h4>",
    unsafe_allow_html=True
)
st.write("---")

# Excel file upload
uploaded_file = st.file_uploader("📁 Upload your data file (.xlsx)", type=["xlsx"])

if uploaded_file is not None:
    df_original = pd.read_excel(uploaded_file)
    st.success("✅ File successfully uploaded!")
    st.write("### 📋 Features used:")
    st.dataframe(df_original.head())

    # Data preprocessing
    columns_to_keep = [
        'ASSET CODE',
        'MANUFACTURER NAME',
        'ASSET FAMILY CODE',
        'COUNTER  OF SERVICE ORDER',
        'SERVICE ORDER ORIGINAL DATE',
        'ASSET STATUS',
        'TIER',
        'PREVENTIVE_CORRECTIVE MAINTENANCE'
    ]

    df_proc = df_original[columns_to_keep].copy()
    df_proc['SERVICE ORDER ORIGINAL DATE'] = pd.to_datetime(df_proc['SERVICE ORDER ORIGINAL DATE'], format='%Y%m%d', errors='coerce')
    df_proc = df_proc[df_proc['ASSET STATUS'] == 'ACTIVE'].copy()
    df_proc = df_proc.sort_values(by=['ASSET CODE', 'SERVICE ORDER ORIGINAL DATE'])

    df_grouped = df_proc.groupby('ASSET CODE').agg(
        MANUFACTURER_NAME=('MANUFACTURER NAME', 'last'),
        ASSET_FAMILY_CODE=('ASSET FAMILY CODE', 'last'),
        TIER=('TIER', 'last'),
        KM_SECOND_TO_LAST=('COUNTER  OF SERVICE ORDER', lambda x: x.iloc[-2] if len(x) > 1 else None),
        TYPE_SECOND_TO_LAST=('PREVENTIVE_CORRECTIVE MAINTENANCE', lambda x: x.iloc[-2] if len(x) > 1 else None),
        MAINTENANCE_COUNT=('SERVICE ORDER ORIGINAL DATE', 'count'),
        LAST_MAINTENANCE_DATE=('SERVICE ORDER ORIGINAL DATE', 'last'),
        SECOND_TO_LAST_MAINTENANCE_DATE=('SERVICE ORDER ORIGINAL DATE', lambda x: x.iloc[-2] if len(x) > 1 else pd.NaT),
    ).reset_index()

    df_grouped['MAINTENANCE_COUNT_BEFORE_LAST'] = df_grouped['MAINTENANCE_COUNT'] - 1
    df_original['ASSET PURCHASE DATE'] = pd.to_datetime(df_original['ASSET PURCHASE DATE'], errors='coerce')
    purchase_dates = df_original.drop_duplicates('ASSET CODE').set_index('ASSET CODE')['ASSET PURCHASE DATE']
    df_grouped['PURCHASE_DATE'] = df_grouped['ASSET CODE'].map(purchase_dates)
    df_grouped['VEHICLE_AGE_DAYS'] = (df_grouped['SECOND_TO_LAST_MAINTENANCE_DATE'] - df_grouped['PURCHASE_DATE']).dt.days
    df_grouped['DAYS_BETWEEN_MAINTENANCE'] = (df_grouped['LAST_MAINTENANCE_DATE'] - df_grouped['SECOND_TO_LAST_MAINTENANCE_DATE']).dt.days
    df_grouped = df_grouped.drop(columns=['PURCHASE_DATE', 'MAINTENANCE_COUNT', 'SECOND_TO_LAST_MAINTENANCE_DATE'])

    df_clean = df_grouped.dropna(subset=['DAYS_BETWEEN_MAINTENANCE', 'KM_SECOND_TO_LAST']).copy()
    df_clean = df_clean[df_clean['DAYS_BETWEEN_MAINTENANCE'] > 0]
    df_clean = df_clean[df_clean['VEHICLE_AGE_DAYS'] > 0]

    # One-Hot Encoding
    categorical_columns = ['MANUFACTURER_NAME', 'TIER', 'TYPE_SECOND_TO_LAST', 'ASSET_FAMILY_CODE']
    df_for_model = pd.get_dummies(df_clean, columns=categorical_columns, drop_first=True)

    # Prepare features and run the model
    model = joblib.load("model_dejavu.pkl")
    feature_names = joblib.load("feature_names.pkl")

    X_new = df_for_model.reindex(columns=feature_names, fill_value=0)

    if st.button("🚀 Predict"):
        predictions = model.predict(X_new)
        st.write("### 📈 Prediction Results:")

        results = pd.DataFrame({
            "License Plate": df_clean["ASSET CODE"].values,
            "Prediction (days until next maintenance)": np.round(predictions, 1)
        })

        st.dataframe(results)
        st.success("✅ Predictions successfully generated!")

else:
    st.info("👆 Upload an Excel file (.xlsx) to view features and generate predictions.")

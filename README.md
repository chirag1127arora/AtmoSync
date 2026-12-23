# AtmoSync: Cold-Chain Monitoring & Risk Intelligence

End-to-end data analytics and machine learning project for monitoring temperature-sensitive shipments (vaccines, insulin pens, biologic injectables, dairy desserts) using IoT logger readings and chain-of-custody logs.

## Project Structure
```text
├── AtmoSync_Complete_Week1_to_4.ipynb   # Full EDA, Cleaning, Feature Engineering & ML
├── AtmoSync_Week_1_Exploration.ipynb    # Week 1: Data Loading & Validation
├── AtmoSync_Week_2_Cleaning_Outliers.ipynb # Week 2: Imputation & IQR Outlier Detection
├── AtmoSync_Week_3_Merging_EDA.ipynb    # Week 3: Master Dataset & Visualizations
├── AtmoSync_Week_4_ML_Risk_Scoring.ipynb # Week 4: Risk Scoring, Isolation Forest & RF
├── app.py                               # Interactive Streamlit Dashboard
├── requirements.txt                     # Python dependencies
└── README.md
```

## Live Deployment (Streamlit Cloud)
1. Push this repository to GitHub (along with exported `atmosync_master_cleaned.csv` and `atmosync_shipment_kpis.csv`).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, select your repository, set **Main file path** to `app.py`, and click **Deploy**.

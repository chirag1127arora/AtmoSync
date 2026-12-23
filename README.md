# AtmoSync: Micro-Climate Arbitrage Analytics

[![Live Streamlit App](https://img.shields.io/badge/Live%20Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://atmosync-ivrcn5kynwcpw964kp9azr.streamlit.app/)

End-to-end **Micro-Climate Arbitrage Analytics** and machine learning project for monitoring temperature- and humidity-sensitive cold-chain shipments (vaccines, insulin pens, biologic injectables, dairy desserts) using IoT logger readings and chain-of-custody logs. It transforms granular micro-climate sensor data into actionable risk intelligence, excursion tracking, and anomaly detection.

## Live Demo
**[Open AtmoSync Intelligence Dashboard](https://atmosync-ivrcn5kynwcpw964kp9azr.streamlit.app/)**

![AtmoSync Dashboard](AtmoSync%20Dashboard.jpg)

## Key Dashboard Highlights
- **Total Shipments:** 20
- **High Risk Shipments:** 13
- **Avg Excursion (%):** 9.8%
- **Anomalous Readings (Isolation Forest):** 60

## Project Structure
```text
AtmoSync/
├── AtmoSync_Complete_Week1_to_4.ipynb     # Complete notebook (Weeks 1–4: EDA to ML)
├── app.py                                 # Interactive Streamlit Dashboard
├── atmosync_master_cleaned.csv            # Cleaned master dataset
├── atmosync_shipment_kpis.csv             # Aggregated shipment KPIs
├── cold_chain_shipment_temperature_and_humidity_*  # Raw dataset files (4 CSVs)
├── AtmoSync Dashboard.jpg                 # Dashboard preview screenshot
├── requirements.txt                       # Python dependencies
└── README.md

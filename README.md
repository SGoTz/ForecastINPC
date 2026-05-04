That is a huge relief! Now that your `.# ForecastINPC: Mexican Inflation Forecasting (April 2026)

This project focuses on forecasting the month-over-month (MoM) inflation rate of Mexico's **Índice Nacional de Precios al Consumidor (INPC)** for April 2026. The analysis utilizes historical data from the Banco de México (Banxico) API, covering the modern inflation-targeting regime (2002–present).

## 📊 Project Overview
The core objective is to compare traditional econometric time-series models against modern machine learning approaches to determine the most reliable predictor for short-term price fluctuations in the Mexican economy.

### Models Implemented:
*   **ARIMA (1, 0, 1):** Baseline autoregressive model.
*   **SARIMA (1, 0, 1)x(1, 0, 1, 12):** Seasonal model designed to capture the 12-month cyclicality of the INPC.
*   **Random Forest Regressor:** A machine learning approach utilizing lagged features (Lags 1, 2, 3, and 12) to identify non-linear relationships.

## 🛠️ Project Structure
ForecastINPC/
├── data/
│   ├── raw/            # Original data from Banxico API
│   └── processed/      # Cleaned MoM inflation series
├── notebooks/
│   └── 01_inpc_model_evaluation.ipynb  # Full analysis and visualizations
├── src/
│   ├── data_fetch.py   # Script to automate API data retrieval
│   └── models.py       # (Optional) Modular model functions
├── requirements.txt    # Project dependencies
└── .gitignore          # Safeguards for .env and .venv

## 📈 Key Findings
*   **Seasonality:** Both the SARIMA decomposition and the Random Forest feature importance plots confirm that **Lag 12** is the most significant predictor, validating the structural 12-month seasonality of Mexican inflation.
*   **Evaluation:** Models were evaluated using a 24-month Pseudo-Out-of-Sample (POOS) loop. While SARIMA showed a lower $RMSFE$ (0.2628), the Diebold-Mariano test ($p = 0.8048$) indicated equal predictive accuracy between the ARIMA and SARIMA during the test period.
*   **April 2026 Forecast:**
    *   **SARIMA Point Forecast:** 0.2301%
    *   **90% Confidence Interval:** [-0.1656%, 0.6258%]

## 🚀 Getting Started
1. **Clone the repo:** `git clone [https://github.com/YOUR_USERNAME/ForecastINPC.git](https://github.com/YOUR_USERNAME/ForecastINPC.git)`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Set up API Token:** Create a `.env` file and add your `BANXICO_TOKEN`.
4. **Run the Fetcher:** `python src/data_fetch.py`
5. **Analyze:** Open `notebooks/01_inpc_model_evaluation.ipynb`.
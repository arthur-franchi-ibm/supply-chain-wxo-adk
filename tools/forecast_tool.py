"""
PUIG Supply Chain Demo - Sales Forecasting Tool

This tool generates sales forecasts for PUIG luxury beauty products using the
Prophet time series forecasting model. It uses historical sales data that reflects
luxury fragrance market patterns, including seasonal variations and premium product
demand characteristics.

The forecasting model helps predict future sales to support inventory planning
and procurement decisions for high-value beauty products.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from prophet import Prophet
import pandas as pd


@tool(description="Generate sales forecast using Prophet model for specified periods and frequency.")
def generate_sales_forecast(freq: str = "W", periods: int = 4) -> list:
    """
    Forecast sales for PUIG luxury products using hardcoded historical data and Prophet model.

    Parameters:
    - freq: Frequency of forecast ('W' for weekly, 'M' for monthly)
    - periods: Number of periods to forecast

    Returns:
    - A list of dictionaries with forecast results:
      - 'date': Forecast date
      - 'predicted_sales': Predicted sales units
      - 'lower_bound': Lower confidence bound
      - 'upper_bound': Upper confidence bound
    """
    try:
        if not isinstance(freq, str) or not freq.strip():
            return [{"error": "Invalid forecast frequency. Provide a non-empty string such as 'W'."}]

        if not isinstance(periods, int) or periods <= 0:
            return [{"error": "Invalid periods value. Provide a positive integer."}]

        # Historical sales data for PUIG luxury fragrances
        # Reflects premium product demand patterns with:
        # - Higher baseline volumes (luxury market scale)
        # - Seasonal peaks (holiday seasons, gift-giving periods)
        # - Growth trend reflecting brand strength
        # - Realistic weekly variations for high-end products
        #
        # Data represents aggregated weekly sales across PUIG portfolio
        # Starting from January 2025, showing typical luxury fragrance patterns
        data = pd.DataFrame(
            {
                "ds": pd.date_range(start="2025-01-01", periods=20, freq="W"),
                "y": [
                    # January - Post-holiday normalization
                    2850, 2920, 2780, 2890,
                    # February - Valentine's Day boost
                    3100, 3250, 3180, 3050,
                    # March - Spring season begins
                    3200, 3280, 3350, 3420,
                    # April - Continued growth
                    3380, 3450, 3520, 3480,
                    # May - Mother's Day impact
                    3650, 3720, 3580, 3640
                ],
            }
        )

        # Train Prophet model with luxury market data
        model = Prophet()
        model.fit(data)
        
        # Generate future predictions
        future = model.make_future_dataframe(periods=periods, freq=freq)
        forecast = model.predict(future)

        # Extract forecast results for requested periods
        result = forecast.tail(periods)[["ds", "yhat", "yhat_lower", "yhat_upper"]]
        return [
            {
                "date": pd.to_datetime(row["ds"]).strftime("%Y-%m-%d"),
                "predicted_sales": round(float(row["yhat"]), 2),
                "lower_bound": round(float(row["yhat_lower"]), 2),
                "upper_bound": round(float(row["yhat_upper"]), 2),
            }
            for _, row in result.iterrows()
        ]
    except Exception as e:
        return [{"error": f"Forecast generation failed: {str(e)}"}]

# Made with Bob

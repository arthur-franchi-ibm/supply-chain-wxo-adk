"""
A função generate_sales_forecast serve para prever vendas futuras com base em dados já definidos. Ela usa a biblioteca Prophet para analisar uma série de vendas semanais e estimar os próximos resultados. Você pode escolher quantas semanas quer prever, e a função retorna uma lista com as datas, os valores esperados e os limites mínimo e máximo da previsão.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from prophet import Prophet
import pandas as pd


@tool(description="Generate sales forecast using Prophet model for specified periods and frequency.")
def generate_sales_forecast(freq: str = "W", periods: int = 4) -> list:
    """
    Forecast sales using hardcoded data and return predictions.

    Parameters:
    - freq: Frequency of forecast ('W' for weekly)
    - periods: Number of periods to forecast

    Returns:
    - A list of dictionaries with forecast results:
      - 'date'
      - 'predicted_sales'
      - 'lower_bound'
      - 'upper_bound'
    """
    try:
        if not isinstance(freq, str) or not freq.strip():
            return [{"error": "Invalid forecast frequency. Provide a non-empty string such as 'W'."}]

        if not isinstance(periods, int) or periods <= 0:
            return [{"error": "Invalid periods value. Provide a positive integer."}]

        # Hardcoded historical sales data
        data = pd.DataFrame(
            {
                "ds": pd.date_range(start="2025-01-01", periods=10, freq="W"),
                "y": [180, 190, 200, 210, 205, 215, 220, 225, 230, 235],
            }
        )

        model = Prophet()
        model.fit(data)
        future = model.make_future_dataframe(periods=periods, freq=freq)
        forecast = model.predict(future)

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

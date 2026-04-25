from prophet import Prophet
import pandas as pd

def run_forecast(csv_path : str, periods: int =30):
    df =  pd.read_csv(csv_path)
    model = Prophet()
    model.fit(df)
    future_predictions = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future_predictions)
    return forecast[['ds','yhat','yhat_lower','yhat_upper']].to_dict(orient='records')

def summarize_forecast(forecast):
    yhat_values = [row["yhat"] for row in forecast]
    if yhat_values[0] < yhat_values[-1]:
        trend = 'up'
    else: trend='down'

    avg_demand = sum(yhat_values)/len(yhat_values)
    min_demand = min([row["yhat_lower"] for row in forecast])
    max_demand = max([row["yhat_upper"] for row in forecast])

    return{
        "trend": trend,
        "avg_demand": round(avg_demand, 2),
        "min_demand": round(min_demand, 2),
        "max_demand": round(max_demand, 2)
    }
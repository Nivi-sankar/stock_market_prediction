from statsmodels.tsa.arima.model import ARIMA

def predict_prices(close_prices, days=5):
    model = ARIMA(close_prices, order=(5,1,0))
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=days)
    return forecast
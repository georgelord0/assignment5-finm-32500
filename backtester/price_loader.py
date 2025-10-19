# backtester/price_loader.py
import numpy as np
import pandas as pd

def generate_random_prices(start_price=100, num_days=100, seed=42) -> pd.Series:
    np.random.seed(seed)
    daily_returns = np.random.normal(0, 0.01, num_days)
    prices = (1 + daily_returns).cumprod() * start_price
    dates = pd.date_range(start='2020-01-01', periods=num_days, freq='D')
    price_series = pd.Series(prices, index=dates)
    return price_series
# backtester/price_loader.py
import numpy as np
import pandas as pd

def load_prices(start_price=100, num_days=100, seed=42) -> pd.Series:
    np.random.seed(seed)
    daily_returns = np.random.normal(0, 0.01, num_days)
    # make returns 100 on a random day to simulate a breakout so tests are not trivial
    breakout_day = np.random.randint(10, 20)
    daily_returns[breakout_day] = 1.0

    # make TWO negative breakout on another random day later
    neg_breakout_day_1 = breakout_day + np.random.randint(10, 20)
    daily_returns[neg_breakout_day_1] = -0.5
    neg_breakout_day_2 = neg_breakout_day_1 + np.random.randint(10, 20)
    daily_returns[neg_breakout_day_2] = -0.5

    prices = (1 + daily_returns).cumprod() * start_price
    dates = pd.date_range(start='2020-01-01', periods=num_days, freq='D')
    price_series = pd.Series(prices, index=dates)
    return price_series
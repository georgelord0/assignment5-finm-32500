# backtester/strategy.py
import numpy as np
import pandas as pd

class VolatilityBreakoutStrategy:
    
    def __init__(self, vol_window:int=20):
        self._vol_window = vol_window

    def signals(self, prices: pd.Series) -> pd.Series:

        rolling_vol = prices.pct_change().rolling(window=self._vol_window).std()
        prev_time_vol = rolling_vol.shift(1)
        current_price_change = prices.pct_change()
        signals = np.where(current_price_change > prev_time_vol, 1, 0) + np.where(current_price_change < -prev_time_vol, -1, 0)
        return pd.Series(signals, index=prices.index)
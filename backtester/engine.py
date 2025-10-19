# backtester/engine.py
import pandas as pd

class Backtester:
    def __init__(self, strategy, broker):
        self.strategy = strategy
        self.broker = broker

    def run(self, prices: pd.Series):
        signals = self.strategy.signals(prices)
        for date, price in prices.items():
            signal = signals.loc[date]

            abs_position_size = 1 # dont go over 1 long or short

            if signal > 0 and self.broker.position < abs_position_size:
                try:
                    self.broker.market_order('buy', abs_position_size, price)
                except ValueError as e:
                    print(f"Buy order on {date} failed: {e}")
            elif signal < 0 and self.broker.position > -abs_position_size:
                try:
                    self.broker.market_order('sell', abs_position_size, price)
                except ValueError as e:
                    print(f"Sell order on {date} failed: {e}")

        return {
            'final_cash': self.broker.cash,
            'final_equity': self.broker.position * prices.iloc[-1] + self.broker.cash
        }
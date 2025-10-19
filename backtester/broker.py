# backtester/broker.py
class Broker:
    def __init__(self, cash: float = 1_000_000):
        self.cash = cash
        self.position = 0

    def market_order(self, side: str, qty: int, price: float):
        # orders with non-positive quantity or price are rejected by being ignored
        if qty <= 0 or price <= 0:
            return
        
        cost = qty * price

        # any side not "buy" or "sell" is rejected by being ignored
        if side == 'buy':
            if cost <= self.cash:
                self.cash -= cost
                self.position += qty
            else: # insufficient cash is raised as an error
                raise ValueError("Insufficient cash for buy order")
        elif side == 'sell':
            if qty <= self.position:
                self.cash += cost
                self.position -= qty
            else: # insufficient position is raised as an error
                raise ValueError("Insufficient position for sell order")
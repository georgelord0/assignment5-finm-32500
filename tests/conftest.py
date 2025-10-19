# tests/conftest.py
import numpy as np, pandas as pd, pytest
from backtester.strategy import VolatilityBreakoutStrategy
from backtester.broker import Broker
from backtester.price_loader import load_prices
from backtester.engine import Engine

@pytest.fixture
def prices():
    # seeded random gaussian prices, same every time
    return load_prices()

@pytest.fixture
def strategy():
    return VolatilityBreakoutStrategy(vol_window=2)

@pytest.fixture
def broker():
    return Broker(cash=1_000)

@pytest.fixture
def engine(strategy, broker):
    return Engine(strategy, broker)
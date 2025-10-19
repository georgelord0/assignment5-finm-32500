# tests/test_strategy.py
import pytest
import pandas as pd
import numpy as np
from tests.conftest import strategy

def test_signals_length(strategy, prices): 
    sig = strategy.signals(prices)
    assert len(sig) == len(prices)

def test_constant_prices(strategy): # Edge case test
    prices = pd.Series([100] * 100)
    signals = strategy.signals(prices)
    assert (signals == 0).all()

def test_positive_breakout(strategy): # strategy logic test
    prices = pd.Series([100, 101, 100, 101, 200, 200])
    signals = strategy.signals(prices)
    # signal[4] should be 1, all others 0
    assert signals.iloc[4] == 1
    assert (signals.drop(index=4) == 0).all()

def test_negative_breakout(strategy): # strategy logic test
    prices = pd.Series([100, 101, 100, 101, 50, 50])
    signals = strategy.signals(prices)
    # signal[4] should be -1, all others 0
    assert signals.iloc[4] == -1
    assert (signals.drop(index=4) == 0).all()

def test_empty_prices(strategy): # Edge case test
    prices = pd.Series(dtype=float)
    signals = strategy.signals(prices)
    # should return empty series
    assert signals.empty

def test_nans_at_head(strategy): # Edge case test
    prices = pd.Series([np.nan, np.nan, 100, 100, 100, 200, 200, 200, 200])
    signals = strategy.signals(prices)
    # first two should be NaN
    assert signals.iloc[0] == 0
    assert signals.iloc[1] == 0
    # signal[5] should be 1, all others 0
    assert signals.iloc[5] == 1
    assert (signals.drop(index=[0,1,5]) == 0).all()

def test_short_series(strategy): # Edge case test
    prices = pd.Series([100])
    signals = strategy.signals(prices)
    assert len(signals) == 1
    assert signals.iloc[0] == 0


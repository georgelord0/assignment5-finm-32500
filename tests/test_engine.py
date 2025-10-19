# tests/test_engine.py
import pytest
from tests.conftest import broker, prices, engine

def test_backtester_executes_trades(prices, engine): # Engine loop test
    results = engine.run(prices)

    assert 'final_cash' in results
    assert 'final_equity' in results
    assert results['final_cash'] > 0
    assert results['final_equity'] > 0

def test_equity_matches_position_value(broker, prices, engine): # Engine loop test
    results = engine.run(prices)

    expected_equity = broker.position * prices.iloc[-1] + broker.cash
    assert results['final_equity'] == expected_equity

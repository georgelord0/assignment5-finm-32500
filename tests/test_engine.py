# tests/test_engine.py
import pytest
from tests.conftest import broker, strategy, prices, engine

def test_backtester_executes_trades(broker, strategy, prices, engine):
    backtester = engine(strategy, broker)
    results = backtester.run(prices)

    assert 'final_cash' in results
    assert 'final_equity' in results
    assert results['final_cash'] > 0
    assert results['final_equity'] > 0

    if broker.position != 0:
        expected_equity = broker.cash + broker.position * prices.iloc[-1]
        assert results['final_equity'] == expected_equity

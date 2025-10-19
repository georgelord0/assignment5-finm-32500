# tests/test_broker.py
import pytest
from tests.conftest import broker

def test_buy_updates_cash_and_pos(broker): # Broker behavior test
    broker.market_order("BUY", 2, 10.0)
    assert (broker.position, broker.cash) == (2, 1000 - 20.0)

def test_sell_updates_cash_and_pos(broker): # Broker behavior test
    broker.market_order("BUY", 5, 10)
    broker.market_order("SELL", 3, 12)
    assert broker.position == 2
    assert broker.cash == 1000 - 50 + 36

def test_ignores_0_qty_orders(broker): # Broker behavior test
    broker.market_order("BUY", 0, 10)
    assert (broker.position, broker.cash) == (0, 1000) # should be unchanged

def test_ignores_negative_qty_orders(broker): # Broker behavior test
    broker.market_order("SELL", -5, 10)
    assert (broker.position, broker.cash) == (0, 1000) # should be unchanged

def test_ignores_invalid_side_orders(broker): # Broker behavior test
    broker.market_order("YOLO", 5, 10)
    assert (broker.position, broker.cash) == (0, 1000) # should be unchanged

def test_rejects_insufficient_cash(broker): # Failure handling test
    with pytest.raises(ValueError):
        broker.market_order("BUY", 2000, 1) # way too expensive when cash is only 1000

def test_rejects_insufficient_position(broker): # Failure handling test
    with pytest.raises(ValueError):
        broker.market_order("SELL", 10, 10) # no position yet, cant sell

  
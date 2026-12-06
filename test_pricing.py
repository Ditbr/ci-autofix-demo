from pricing import shipping_fee, subtotal
from receipt import receipt_total


def test_subtotal_adds_all_prices():
    assert subtotal([30, 40]) == 70


def test_shipping_threshold():
    assert shipping_fee(99) == 10
    assert shipping_fee(100) == 0
    assert shipping_fee(101) == 0


def test_receipt_includes_shipping():
    assert receipt_total([30, 40]) == 80

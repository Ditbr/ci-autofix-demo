def subtotal(prices, currency):
    return sum(prices)


def shipping_fee(order_total):
    return 0 if order_total >= 100 else 10

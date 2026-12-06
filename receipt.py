from pricing import shipping_fee, subtotal


def receipt_total(prices):
    order_total = subtotal(*prices)
    return order_total + shipping_fee(order_total)

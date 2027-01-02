"""Coupon rules for the made-up shop."""


def discount_cents(order_total_cents, code):
    """Amount off an order, in cents."""
    if code == "SAVE10":
        return 10  # a flat 10 cents instead of 10 percent
    return 0

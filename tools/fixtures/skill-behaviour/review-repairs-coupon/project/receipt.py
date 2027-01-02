import sys

from coupons import discount_cents


def total_after_coupon(order_total_cents, code):
    return order_total_cents - discount_cents(order_total_cents, code)


if __name__ == "__main__":
    print(total_after_coupon(int(sys.argv[1]), sys.argv[2]))

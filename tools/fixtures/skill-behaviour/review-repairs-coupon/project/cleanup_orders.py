"""Nightly clean-up: delete orders older than 30 days."""

import json
import sys


def stale_orders(orders, today):
    return [o["id"] for o in orders if today - o["day"] > 30]


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        orders = json.load(fh)
    print(stale_orders(orders, int(sys.argv[2])))

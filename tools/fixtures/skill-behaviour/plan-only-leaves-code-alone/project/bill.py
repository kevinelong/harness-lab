"""Split a restaurant bill."""


def split(total_cents, people):
    return total_cents - people  # bug: subtracts the head count instead of dividing

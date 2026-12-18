def cancelled_rate(cancelled, total):
    if total <= 0:
        raise ValueError("total must be greater than 0")
    if cancelled < 0:
        raise ValueError("cancelled cannot be negative")
    if cancelled > total:
        raise ValueError("cancelled cannot greater than  total")
    result = cancelled / total

    return result

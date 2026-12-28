"""Tuesday: collections.

A transaction is a dict: {"amount": 12.5, "category": "food"}
"""

from collections import defaultdict


def totals_plain(transactions: list[dict]) -> dict[str, float]:
    """Total amount per category, using a plain dict.

    Hint: totals.get(key, 0) is Java's getOrDefault.
    """
    result: dict[str, float] = {}
    for transaction in transactions:
        amount = transaction["amount"]
        category = transaction["category"]
        result[category] = result.get(category, 0) + amount
    return result


def totals_defaultdict(transactions: list[dict]) -> dict[str, float]:
    """The same result, using collections.defaultdict."""
    result: defaultdict[str, float] = defaultdict(float)
    for transaction in transactions:
        amount = transaction["amount"]
        category = transaction["category"]
        result[category] += amount
    return result


def large_amounts(transactions: list[dict]) -> list[float]:
    """The amounts over 100, in order, using a list comprehension."""
    return [transaction["amount"] for transaction in transactions if transaction["amount"] > 100]

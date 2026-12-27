"""Thursday: classes. Replace each placeholder below."""


class InsufficientFunds:
    """Make this a custom exception (extend Exception)."""


class Account:
    """Make this a @dataclass with `owner: str` and `balance: float = 0`.

    deposit(amount) adds to the balance.
    withdraw(amount) subtracts, or raises InsufficientFunds and changes nothing.
    """

    def __init__(self, *args, **kwargs):
        raise NotImplementedError  # delete this: @dataclass writes __init__ for you


# Add a Notifier Protocol (from typing) with one method: notify(message: str) -> str
# Java note: a class matches a Protocol by having the method. There is no `implements`.


class EmailNotifier:
    def notify(self, message: str) -> str:
        """Return "Email: " followed by the message."""
        raise NotImplementedError


class SmsNotifier:
    def notify(self, message: str) -> str:
        """Return "SMS: " followed by the message."""
        raise NotImplementedError

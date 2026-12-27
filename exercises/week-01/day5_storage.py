"""Friday: save and load accounts as JSON with pathlib."""

from pathlib import Path

from day4_accounts import Account


def save_accounts(path: Path, accounts: list[Account]) -> None:
    """Hint: dataclasses.asdict, json.dumps and path.write_text."""
    raise NotImplementedError


def load_accounts(path: Path) -> list[Account]:
    """Return an empty list if the file does not exist. Hint: Account(**record)."""
    raise NotImplementedError

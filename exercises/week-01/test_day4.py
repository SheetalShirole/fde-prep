import pytest


def test_account_starts_at_zero_and_takes_deposits(exercise):
    account = exercise("day4_accounts").Account("Ana")
    assert account.balance == 0
    account.deposit(50)
    assert account.balance == 50


def test_withdraw(exercise):
    account = exercise("day4_accounts").Account("Ana", 100)
    account.withdraw(100)
    assert account.balance == 0


def test_withdraw_too_much_changes_nothing(exercise):
    module = exercise("day4_accounts")
    account = module.Account("Ana", 20)
    with pytest.raises(module.InsufficientFunds):
        account.withdraw(21)
    assert account.balance == 20


def test_both_notifiers(exercise):
    module = exercise("day4_accounts")
    notifiers = [module.EmailNotifier(), module.SmsNotifier()]
    assert [n.notify("hi") for n in notifiers] == ["Email: hi", "SMS: hi"]
    assert hasattr(module, "Notifier"), "add the Notifier Protocol"

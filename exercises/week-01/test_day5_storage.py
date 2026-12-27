def test_accounts_survive_a_round_trip(exercise, tmp_path):
    storage = exercise("day5_storage")
    path = tmp_path / "accounts.json"
    accounts = [storage.Account("Ana", 10.5), storage.Account("Zoë", 0)]
    storage.save_accounts(path, accounts)
    assert storage.load_accounts(path) == accounts


def test_missing_file_gives_empty_list(exercise, tmp_path):
    assert exercise("day5_storage").load_accounts(tmp_path / "none.json") == []

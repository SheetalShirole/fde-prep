SAMPLE = [
    {"amount": 40, "category": "food"},
    {"amount": 150, "category": "travel"},
    {"amount": 60, "category": "food"},
]


def test_total_by_category(exercise):
    assert exercise("transactions").total_by_category(SAMPLE) == {"food": 100, "travel": 150}


def test_amounts_over_default_limit(exercise):
    assert exercise("transactions").amounts_over(SAMPLE) == [150]


def test_amounts_over_custom_limit(exercise):
    assert exercise("transactions").amounts_over(SAMPLE, limit=50) == [150, 60]


def test_main_prints_each_category(exercise, capsys):
    exercise("main").main()
    output = capsys.readouterr().out
    assert "food" in output and "20" in output
    assert "rent" in output and "900" in output

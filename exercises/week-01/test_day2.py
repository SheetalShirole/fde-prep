SAMPLE = [
    {"amount": 12.5, "category": "food"},
    {"amount": 900, "category": "rent"},
    {"amount": 7.5, "category": "food"},
    {"amount": 100, "category": "travel"},
    {"amount": 100.5, "category": "travel"},
]
TOTALS = {"food": 20.0, "rent": 900, "travel": 200.5}


def test_totals_plain(exercise):
    assert exercise("day2_collections").totals_plain(SAMPLE) == TOTALS


def test_totals_plain_empty(exercise):
    assert exercise("day2_collections").totals_plain([]) == {}


def test_totals_defaultdict(exercise):
    assert exercise("day2_collections").totals_defaultdict(SAMPLE) == TOTALS


def test_large_amounts_excludes_exactly_100(exercise):
    assert exercise("day2_collections").large_amounts(SAMPLE) == [900, 100.5]


def test_input_is_not_changed(exercise):
    copy = [dict(t) for t in SAMPLE]
    exercise("day2_collections").totals_plain(copy)
    assert copy == SAMPLE

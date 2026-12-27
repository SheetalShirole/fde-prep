import pytest


def test_fizzbuzz_first_fifteen(exercise):
    result = exercise("day1_basics").fizzbuzz(15)
    assert result == ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                      "11", "Fizz", "13", "14", "FizzBuzz"]


def test_fizzbuzz_zero_is_empty(exercise):
    assert exercise("day1_basics").fizzbuzz(0) == []


def test_fizzbuzz_returns_strings(exercise):
    assert all(isinstance(item, str) for item in exercise("day1_basics").fizzbuzz(7))


def test_grade_boundaries(exercise):
    grade = exercise("day1_basics").grade
    assert [grade(s) for s in (90, 80, 70, 60, 59)] == ["A", "B", "C", "D", "F"]


def test_grade_extremes(exercise):
    grade = exercise("day1_basics").grade
    assert (grade(100), grade(0)) == ("A", "F")


def test_grade_rejects_impossible_scores(exercise):
    grade = exercise("day1_basics").grade
    for score in (-1, 101):
        with pytest.raises(ValueError):
            grade(score)

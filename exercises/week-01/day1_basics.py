"""Monday: types and control flow."""


def fizzbuzz(n: int) -> list[str]:
    """Return a string for each number from 1 to n.

    Multiples of 3 become "Fizz", of 5 "Buzz", of both "FizzBuzz".
    Any other number is the number as a string.
    Java note: range(1, n + 1) stops before its second argument.
    """
    raise NotImplementedError


def grade(score: int) -> str:
    """90 and up is A, 80 is B, 70 is C, 60 is D, anything lower is F.

    Raise ValueError if the score is not between 0 and 100.
    Java note: it is `elif`, and you can chain comparisons: 0 <= score <= 100.
    """
    raise NotImplementedError

"""Monday: types and control flow."""


def fizzbuzz(n: int) -> list[str]:
    """Return a string for each number from 1 to n.

    Multiples of 3 become "Fizz", of 5 "Buzz", of both "FizzBuzz".
    Any other number is the number as a string.
    Java note: range(1, n + 1) stops before its second argument.
    """
    result: list[str] = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def grade(score: int) -> str:
    """90 and up is A, 80 is B, 70 is C, 60 is D, anything lower is F.

    Raise ValueError if the score is not between 0 and 100.
    Java note: it is `elif`, and you can chain comparisons: 0 <= score <= 100.
    """
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

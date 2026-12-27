def main() -> None:
    print("Hello from fde-prep")


if __name__ == "__main__":
    main()


x: int = 5                 # type hints are optional; nothing checks them at runtime
name = "Ana"               # no declarations, no semicolons
balance = None             # None instead of null; True/False are capitalised

nums = [3, 1, 2]           # list (like ArrayList)
totals = {"food": 10.5}    # dict (like HashMap)
len(nums), nums[-1]        # length, and the last item

for n in nums:             # for-each is the default loop
    print(n)               # indentation IS the block: no braces
for i, n in enumerate(nums):
    print(i, n)            # index and value together

f"{name} has {12.5:.2f}"   # f-strings instead of String.format
s = "fintech"
s[1:4], s[::2]             # slicing: [start:stop:step]

def add(a: int, b: int = 0) -> int:   # default arguments, no overloading needed
    return a + b
add(2), add(2, b=3)        # keyword arguments

[1, 2] == [1, 2]           # == compares values (like .equals)
[1, 2] is [1, 2]           # `is` compares identity (like == on objects in Java)
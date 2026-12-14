"""A tiny calculator. Standard library only."""
import sys

VERSION = "1.0.0"


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


OPERATIONS = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}


def main(argv):
    if len(argv) != 4 or argv[1] not in OPERATIONS:
        print("usage: python calc.py {add|subtract|multiply|divide} A B")
        return 2
    print(OPERATIONS[argv[1]](float(argv[2]), float(argv[3])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

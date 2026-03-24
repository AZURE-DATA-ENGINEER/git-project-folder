"""
calculator.py
-------------
A simple arithmetic calculator with input validation and error handling.
Demonstrates clean Python structure suitable for a GitHub project.
"""


def get_number(prompt: str) -> float:
    """Prompt the user for a number, retrying on invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input. Please enter a numeric value.")


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers. Raises ZeroDivisionError if b is 0."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS: dict[str, callable] = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
}


def show_menu() -> None:
    print("\n" + "=" * 30)
    print("       Simple Calculator")
    print("=" * 30)
    for key, (symbol, _) in OPERATIONS.items():
        print(f"  [{key}]  {symbol}")
    print("  [q]  Quit")
    print("=" * 30)


def main() -> None:
    """Entry point — run an interactive calculator loop."""
    print("Welcome to Calculator v1.0")

    while True:
        show_menu()
        choice = input("Select an operation: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("  ⚠  Invalid choice. Try again.")
            continue

        symbol, operation = OPERATIONS[choice]
        a = get_number("Enter first number : ")
        b = get_number("Enter second number: ")

        try:
            result = operation(a, b)
            print(f"\n  ✔  {a} {symbol} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"\n  ✘  Error: {e}")


if __name__ == "__main__":
    main()

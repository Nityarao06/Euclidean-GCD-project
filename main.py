"""
Euclidean Algorithm for GCD - Cryptography Mini Project (Prototype)

Rule: gcd(a, b) = gcd(b, a mod b), and gcd(a, 0) = a
Run with:  python main.py
"""


def gcd_with_steps(a, b):
    """Find GCD using the Euclidean algorithm and record each step."""
    a, b = abs(a), abs(b)
    steps = []
    while b != 0:
        q, r = a // b, a % b
        steps.append(f"{a} = {b} x {q} + {r}")
        a, b = b, r
    return a, steps


def read_int(prompt):
    """Keep asking until the user enters a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def main():
    print("=== Euclidean Algorithm for GCD ===")
    while True:
        a = read_int("\nEnter first number : ")
        b = read_int("Enter second number: ")

        if a == 0 and b == 0:
            print("GCD(0, 0) is undefined.")
        else:
            result, steps = gcd_with_steps(a, b)
            print("\nSteps:")
            for step in steps:
                print("  ", step)
            print(f"\nGCD({a}, {b}) = {result}")

        again = input("\nTry another pair? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()

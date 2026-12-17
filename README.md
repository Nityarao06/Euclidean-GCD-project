# Euclidean Algorithm for GCD

A simple **Cryptography mini project (prototype)** in Python that finds the
Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm
and shows every step.

## What is the Euclidean Algorithm?

The GCD of two numbers is the largest number that divides both of them.
The algorithm repeats one rule until the remainder becomes 0:

```
gcd(a, b) = gcd(b, a mod b)      and      gcd(a, 0) = a
```

**Example: gcd(48, 18)**

```
48 = 18 x 2 + 12
18 = 12 x 1 + 6
12 =  6 x 2 + 0   <- remainder is 0, so GCD = 6
```

## Why it matters in Cryptography

Algorithms like RSA need two numbers to be co-prime (their GCD is 1).
The Euclidean algorithm is the standard way to check this.

## Files

| File | Purpose |
|------|---------|
| `main.py` | The complete program |
| `README.md` | Project description |

## How to Run

1. Install Python 3.8 or higher.
2. Download or clone this repository.
3. Open a terminal in the project folder and run:
   ```
   python main.py
   ```

## Sample Output

```
Enter first number : 48
Enter second number: 18

Steps:
   48 = 18 x 2 + 12
   18 = 12 x 1 + 6
   12 = 6 x 2 + 0

GCD(48, 18) = 6
```

## Author

B.Nitya - 3rd Year B.Tech, Geethanjali College of Engineering and Technology

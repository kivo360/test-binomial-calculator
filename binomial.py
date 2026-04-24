from math import factorial


def binomial_coefficient(n: int, k: int) -> int:
    """Calculate the binomial coefficient C(n, k) = n! / (k! * (n-k)!)"""
    return factorial(n) // (factorial(k) * factorial(n - k))


def main():
    n, k = 50, 25
    result = binomial_coefficient(n, k)
    print(f"C({n},{k}) = {result}")


if __name__ == "__main__":
    main()

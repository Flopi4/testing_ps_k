def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def factorial(n):
    if n < 0:
        raise ValueError("negative number")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_even(n):
    return n % 2 == 0


def main():
    print("add(2, 3) =", add(2, 3))
    print("divide(10, 4) =", divide(10, 4))
    print("factorial(5) =", factorial(5))
    print("is_even(7) =", is_even(7))


if __name__ == "__main__":
    main()

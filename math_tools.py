"""Mathematical utilities."""
import math


def factorial(number):
    if not isinstance(number, int) or number < 0:
        raise ValueError("Enter a non-negative integer.")
    return math.factorial(number)


def compound_interest(principal, annual_rate, years, compounds_per_year=1):
    if principal < 0 or annual_rate < 0 or years < 0 or compounds_per_year <= 0:
        raise ValueError("Values must be non-negative and compounding frequency positive.")
    amount = principal * (1 + annual_rate / (100 * compounds_per_year)) ** (compounds_per_year * years)
    return amount - principal


def trigonometry(angle_degrees):
    radians = math.radians(angle_degrees)
    return {
        "sin": math.sin(radians),
        "cos": math.cos(radians),
        "tan": None if math.isclose(math.cos(radians), 0, abs_tol=1e-12) else math.tan(radians)
    }


def area(shape, *dimensions):
    shape = shape.lower()
    if shape == "circle" and len(dimensions) == 1:
        return math.pi * dimensions[0] ** 2
    if shape == "rectangle" and len(dimensions) == 2:
        return dimensions[0] * dimensions[1]
    if shape == "square" and len(dimensions) == 1:
        return dimensions[0] ** 2
    if shape == "triangle" and len(dimensions) == 2:
        return 0.5 * dimensions[0] * dimensions[1]
    if shape == "triangle" and len(dimensions) == 3:
        a, b, c = dimensions
        s = (a + b + c) / 2
        if min(a, b, c) <= 0 or s <= max(a, b, c):
            raise ValueError("The three sides do not form a valid triangle.")
        return math.sqrt(s * (s-a) * (s-b) * (s-c))
    raise ValueError("Unsupported shape or incorrect dimensions.")

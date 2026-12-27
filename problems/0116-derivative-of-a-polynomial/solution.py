def poly_term_derivative(c: float, x: float, n: float) -> float:
    # Your code here
    res = c * n * x ** (n-1)
    return res
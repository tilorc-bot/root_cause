"""A stand-in for SymPy in the tests: two functions, each with a bug."""
from sympy.adding import add
from sympy.multiplying import mul

__all__ = ["add", "mul"]

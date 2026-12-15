import sys

from sympy import mul

try:
    mul(0, 3)
except ValueError as e:
    print(f"BUG [mul 0 3] exception: ValueError: {e}")
    sys.exit(1)
print("OK [mul 0 3]")

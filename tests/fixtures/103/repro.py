import sys

from sympy import add

if add(0, 0) == 0:
    print("OK [add 0 0]")
    sys.exit(0)
print(f"BUG [add 0 0] wrong-result: gave {add(0, 0)}, expected 0")
sys.exit(1)

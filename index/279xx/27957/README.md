# 27957: Wrong result from triple integral with radicals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27957](https://github.com/sympy/sympy/issues/27957) |
| **State** | open |
| **Labels** | `integrals`, `limits` |
| **Opened** | 2025-04-16 |
| **Updated** | 2025-04-16 |

## Body

This is from SO:
https://stackoverflow.com/questions/79576909/python-sympy-vs-matlab-discrepancy-in-calculating-a-triple-integral

This code computes the same triple integral two ways using either Cartesian or polar coordinates:
```python
import sympy as sp

# Define symbolic variables
l1, l2, l3, ell = sp.symbols('l1 l2 l3 ell', real=True, positive=True)
r, theta, phi = sp.symbols('r theta phi', real=True, positive=True)

# Integral A (Cartesian coordinates)
integrand_A = (1 - l1) * (1 - l2) * (1 - l3)
A = sp.integrate(integrand_A,
 (l1, 0, sp.sqrt(ell**2 - l2**2 - l3**2)),
  (l2, 0, sp.sqrt(ell**2 - l3**2)),
   (l3, 0, ell))

# Integral B (Spherical coordinates)
x = r * sp.sin(theta) * sp.cos(phi)
y = r * sp.sin(theta) * sp.sin(phi)
z = r * sp.cos(theta)
integrand_B = (1 - x) * (1 - y) * (1 - z) * r**2 * sp.sin(theta)
B = sp.integrate(integrand_B,
 (phi, 0, sp.pi/2),
  (theta, 0, sp.pi/2),
   (r, 0, ell))

# Display results
print("Result from Cartesian coordinates:")
print(A)
print("\nResult from Spherical coordinates:")
print(B)
print("\nAre they equal?")
assert A.equals(B)
```
The result for B is computed correctly however on current master A is computed as nan:
```console
$ python t.py
Result from Cartesian coordinates:
nan

Result from Spherical coordinates:
-ell**6/48 + ell**5/5 - 3*pi*ell**4/16 + pi*ell**3/6

Are they equal?
Traceback (most recent call last):
  File "/stuff/current/active/sympy/t.py", line 30, in <module>
    assert A.equals(B)
           ^^^^^^^^^^^
AssertionError
```

In SymPy 1.12 both integrals were computed correctly so this was working but then became broken. I bisected the cause to dac89dbd2ca9cfe28b536c1cf72ba548df171d50 from gh-25850 which is a change in the limits code. I assume that somehow a limit is computed incorrectly or is not computed or something and then that leads to the integral having the wrong result somehow.

CC @anutosh491 @saicharan2804 

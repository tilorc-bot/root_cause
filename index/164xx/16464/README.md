# 16464: Lambdify loses precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16464](https://github.com/sympy/sympy/issues/16464) |
| **State** | open |
| **Labels** | `core.evalf`, `utilities.lambdify` |
| **Opened** | 2019-03-27 |
| **Updated** | 2019-03-28 |

## Body

This appears to be related to issue #8818, but it is not restricted to the 'mpmath' module.

Specifically, lambdify loses precision when the enclosed function contains floating point terms of higher-than-normal precision.

Test code:
```python
import mpmath as mp
import sympy as sp
mp.mp.dps = 50 # Just in case

x = sp.symbols('x')

f = sp.sqrt(2)-x
g = f.evalf(n=16)
h = f.evalf(n=32)

print('Sympy version ' + sp.__version__)
print('Functions')
print(f)
print(g)
print(h)

# Substitute:

print('Substitute')
print(sp.N(f.subs({x:sp.sqrt(2)}),48))
# Expected: 0
print(sp.N(g.subs({x:sp.sqrt(2)}),48))
# Expected: O(10^-16)
print(sp.N(h.subs({x:sp.sqrt(2)}),48))
# Expected: O(10^-32)

l1 = sp.lambdify(x,f,modules='sympy')
l2 = sp.lambdify(x,g,modules='sympy')
l3 = sp.lambdify(x,h,modules='sympy')

# Lambdify
print('Lambdify')
print(sp.N(l1(sp.sqrt(2)),48))
# Expected: 0
print(sp.N(l2(sp.sqrt(2)),48))
# Expected: O(10^-16)
print(sp.N(l3(sp.sqrt(2)),48))
# Expected: O(10^-32)
```

Prints:

```
Sympy version 1.3
Functions
-x + sqrt(2)
-x + 1.414213562373095
-x + 1.4142135623730950488016887242097
Substitute
0
1.34062062876423898400993134914443409893233202620e-17
4.83556557829952435259872215411537137823424415914e-34
Lambdify
0
-1.25371671790502177712854645019908198073176679738e-16
9.66729331345291303718716885982558644268233202620e-17
```

The expected behaviour with lambdify and the 'sympy' module would be for lambdify(x,f)(y) to be equal to f.subs({x:y})

# 19429: Unexpected result after polynomial zero-vector multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19429](https://github.com/sympy/sympy/issues/19429) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2020-05-26 |
| **Updated** | 2020-05-29 |

## Body

Hi, 

When I have two or more zero polynomials in a vector, I am not able to simplify the answer. This is causing me problems downstream in my logic and it makes printing difficult. Here is an example:

```
import sympy as sym

x = sym.Symbol('x')

b1 = sym.Poly(3*x**2 + x, x)
b2 = sym.Poly(2*x**3 + x**2 + 4, x)
b = sym.Matrix([b1,b2])

c1 = sym.Poly(5*x, x)
c2 = sym.Poly(x**7+x**5+3, x)
c = sym.Matrix([c1,c2])

# Calculate b dot c. Works as expected.
d = b.T*c
print('d orig',d)
# Does not simplify automatically. Simplify it manually.
d = d.applyfunc(lambda p: p.collect(x))
print('d simp',d)

# Create zero vector
e1 = sym.Poly(0, x)
e2 = sym.Poly(0, x)
e = sym.Matrix([e1,e2])

# Does not work as expected
f = (b.T*e) + sym.Matrix([b1])
print('\nf orig',f)
f = f.applyfunc(lambda p: p.collect(x))
print('f simp',f)

# Expected
g = sym.Matrix([b[0]*e[0] + b[1]*e[1] + b1])
print('\ng expe',g)
```

This prints:
```
d orig Matrix([[Poly(15*x**3 + 5*x**2, x, domain='ZZ') + Poly(2*x**10 + x**9 + 2*x**8 + 5*x**7 + 4*x**5 + 6*x**3 + 3*x**2 + 12, x, domain='ZZ')]])
d simp Matrix([[Poly(2*x**10 + x**9 + 2*x**8 + 5*x**7 + 4*x**5 + 21*x**3 + 8*x**2 + 12, x, domain='ZZ')]])

f orig Matrix([[Poly(3*x**2 + x, x, domain='ZZ') + 2*Poly(0, x, domain='ZZ')]])
f simp Matrix([[Poly(3*x**2 + x, x, domain='ZZ') + 2*Poly(0, x, domain='ZZ')]])

g expe Matrix([[Poly(3*x**2 + x, x, domain='ZZ')]])
```
Is this a bug? I would like the `2*Poly(0, x, domain='ZZ')` to be removed from the result.

Thanks!

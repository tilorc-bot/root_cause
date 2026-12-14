# 22673: Roots of a polynomial over a finite field computed regardless of specified polynomial domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22673](https://github.com/sympy/sympy/issues/22673) |
| **State** | open |
| **Labels** | `Documentation`, `polys` |
| **Opened** | 2021-12-14 |
| **Updated** | 2021-12-31 |

## Body


Is this a bug or am I getting something wrong here?

Setup environment:

```python
In [1]: import sympy

In [2]: sympy.init_session()
IPython console for SymPy 1.9 (Python 3.9.7-64-bit) (ground types: gmpy)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at https://docs.sympy.org/1.9/
```

Define finite field of order 7, and polynomial for which the field is splitting field.
That is all elements of the field are roots of the polynomial.

```python
In [3]: F = FiniteField(7); F
Out[3]: GF(7)

In [4]: p = Poly(x**7 - x, domain=F); p
Out[4]: Poly(x**7 - x, x, modulus=7)
```

Output all field elements:

```python
In [5]: [int(F(n)) for n in range(0,7)]
Out[5]: [0, 1, 2, 3, -3, -2, -1]
```

Testing all field elements with the polynomial.
Just make sure that each of them is a root of the polynomial.
Result looks right:

```python
In [6]: [p.subs(x, F(n)) for n in range(0,7)]
Out[6]: [0, 0, 0, 0, 0, 0, 0]
```

Just to make difference: test over plain polynomial expression regardless of finite field domain.
Result also makes sense:

```python
In [7]: [p.expr.subs(x, F(n)) for n in range(0,7)]
Out[7]: [0, 0, 126, 2184, -2184, -126, 0]
```

And now let's get roots of the polynomial...
⁉️⁉️⁉️ :warning: **Looks like provided Poly domain is ignored:**

```python
In [8]: p.all_roots()
Out[8]: 
⎡            1   √3⋅i    1   √3⋅i  1   √3⋅i  1   √3⋅i⎤
⎢-1, 0, 1, - ─ - ────, - ─ + ────, ─ - ────, ─ + ────⎥
⎣            2    2      2    2    2    2    2    2  ⎦

In [9]: p.all_roots(radicals=False)
Out[9]: 
⎡                 ⎛ 2           ⎞         ⎛ 2           ⎞         ⎛ 2           ⎞         ⎛ 2           ⎞⎤
⎣-1, 0, 1, CRootOf⎝x  + x + 1, 0⎠, CRootOf⎝x  + x + 1, 1⎠, CRootOf⎝x  - x + 1, 0⎠, CRootOf⎝x  - x + 1, 1⎠⎦

```

Let's try another way...
Get the polynomial factors and then get roots of each factor.
Now result makes sense:

```python
In [10]: c,factors = p.factor_list(); (c, factors)
Out[10]: 
(1,
 [(Poly(x, x, modulus=7), 1),
  (Poly(x + 1, x, modulus=7), 1),
  (Poly(x + 2, x, modulus=7), 1),
  (Poly(x + 3, x, modulus=7), 1),
  (Poly(x - 3, x, modulus=7), 1),
  (Poly(x - 2, x, modulus=7), 1),
  (Poly(x - 1, x, modulus=7), 1)])

In [11]: [f.all_roots() for f,n in factors]
Out[11]: [[0], [-1], [-2], [-3], [3], [2], [1]]
```

This also works as expected:
```python
In [12]: factor_list(p)
Out[12]: 
(1,
 [(Poly(x, x, modulus=7), 1),
  (Poly(x + 1, x, modulus=7), 1),
  (Poly(x + 2, x, modulus=7), 1),
  (Poly(x + 3, x, modulus=7), 1),
  (Poly(x - 3, x, modulus=7), 1),
  (Poly(x - 2, x, modulus=7), 1),
  (Poly(x - 1, x, modulus=7), 1)])

In [13]: factor_list(p.expr)
Out[13]: 
⎛   ⎡                                ⎛ 2           ⎞  ⎛ 2           ⎞⎤⎞
⎝1, ⎣(x - 1, 1), (x, 1), (x + 1, 1), ⎝x  - x + 1, 1⎠, ⎝x  + x + 1, 1⎠⎦⎠

In [14]: factor_list(p.expr, domain=F)
Out[14]:
(1,
 [(x, 1),
  (x + 1, 1),
  (x + 2, 1),
  (x + 3, 1),
  (x - 3, 1),
  (x - 2, 1),
  (x - 1, 1)])
```

⁉️⁉️⁉️ :warning: This method behavior also very strange...
According to the documentation, it looks like it can handle Poly as input, but it don't:

```python
In [15]: factor(p)
Out[15]: Poly(x**7 - x, x, domain='ZZ') # <-- WTF ⁉️

In [16]: factor(p, domain=F)
Out[16]: Poly(x**7 - 14*x**5 + 49*x**3 - 36*x, x, domain='ZZ') # <-- WTF ⁉️

In [17]: factor(p.expr, domain=F)
Out[17]: x⋅(x - 3)⋅(x - 2)⋅(x - 1)⋅(x + 1)⋅(x + 2)⋅(x + 3)
```

⁉️⁉️⁉️ :warning: It looks like this method is broken too:

```python
In [18]: roots(p)
Out[18]: 
⎧                     1   √3⋅i       1   √3⋅i     1   √3⋅i     1   √3⋅i   ⎫
⎨-1: 1, 0: 1, 1: 1, - ─ - ────: 1, - ─ + ────: 1, ─ - ────: 1, ─ + ────: 1⎬
⎩                     2    2         2    2       2    2       2    2     ⎭

In [19]: roots(p, domain=F)
Out[19]: 
⎧                     1   √3⋅i       1   √3⋅i     1   √3⋅i     1   √3⋅i   ⎫
⎨-1: 1, 0: 1, 1: 1, - ─ - ────: 1, - ─ + ────: 1, ─ - ────: 1, ─ + ────: 1⎬
⎩                     2    2         2    2       2    2       2    2     ⎭

In [20]: roots(p.expr, domain=F)
Out[20]: 
⎧                     1   √3⋅i       1   √3⋅i     1   √3⋅i     1   √3⋅i   ⎫
⎨-1: 1, 0: 1, 1: 1, - ─ - ────: 1, - ─ + ────: 1, ─ - ────: 1, ─ + ────: 1⎬
⎩                     2    2         2    2       2    2       2    2     ⎭
```


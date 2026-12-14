# 28091: Multiple Heaviside functions in Integral behave weird.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28091](https://github.com/sympy/sympy/issues/28091) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2025-05-25 |
| **Updated** | 2025-06-20 |

## Body

This is very likely a duplicate of a similar bug, but I think my examples below could work as a test to see if it is fixed or for investigation.

Examples:
```py
>>> sympy.integrate(Heaviside(x-0) * Heaviside(-x+1),(x,-sympy.oo,sympy.oo))
1
>>> sympy.integrate(Heaviside(x-1/3) * Heaviside(-x+2/3),(x,-sympy.oo,sympy.oo))
0.3333333333
>>> sympy.integrate(Heaviside(x-1/3) * Heaviside(-x+2/3)* Heaviside(x-0) * Heaviside(-x+1) ,(x,-sympy.oo,sympy.oo))
1.3333333333
````
where the last result should also be 1/3. Here a sanity check:

https://www.wolframalpha.com/input?i=integrate+from+-inf+to+inf+Heaviside%28x-1%2F3%29+*+Heaviside%28-x%2B2%2F3%29*+Heaviside%28x-0%29+*+Heaviside%28-x%2B1%29

Given that a Boxcar function works as expected:
```py
>>> sympy.integrate((Heaviside(x-1/3) - Heaviside(x-2/3))*( Heaviside(x-0) - Heaviside(x-1) **),(x,-sympy.oo,sympy.oo))
0.33333333
````

I guess the problem is when there are more that 3 Heaviside functions involved. 3 still seems ok:

```py
>>> sympy.integrate( Heaviside(-x+2/3)*Heaviside(x-0) * Heaviside(-x+1),(x,-sympy.oo,sympy.oo))
0.666666666
>>> sympy.integrate( Heaviside(x-1/3)*Heaviside(x-0) * Heaviside(-x+1),(x,-sympy.oo,sympy.oo))
0.666666666
````

EDIT:

3 Heavisides also seem to fail here: 

```py
>>> sympy.integrate(Heaviside(x-1/3) * Heaviside(-x+2/3)*( Heaviside(x-0) - Heaviside(x-1) ) ,(x,-sympy.oo,sympy.oo))
1.33333333
```

which should evaluate to 1/3.

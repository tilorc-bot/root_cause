# 17956: erf and erfc functions do not combine to simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17956](https://github.com/sympy/sympy/issues/17956) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-11-25 |
| **Updated** | 2019-11-27 |

## Body

Simplifying does not seem to combine erf and erfc functions when they contain the same argument. erf(x) + erfc(x) = 1.
e.g. 
```python
m = sympy.Symbol('m', constant=True, real=True, positive=True)
w = sympy.Symbol('omega', constant=True, real=True, positive=True)
hbar = sympy.Symbol('hbar', constant=True, real=True, positive=True)
x = sympy.Symbol('x', real=True)

psi_t_0 = (1 - 2 * sympy.sqrt(m * w/hbar)* x)**2 * sympy.exp(-m * w / 2/ hbar * x * x)
```

returns this:
<img width="276" alt="Screen Shot 2019-11-24 at 6 10 13 PM" src="https://user-images.githubusercontent.com/5331996/69506976-bb3f2a00-0ee5-11ea-8826-7159f9322e17.png">

Sympy version 1.4
Python version 3.7.4


# 28088: Infinite loop calculating erf()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28088](https://github.com/sympy/sympy/issues/28088) |
| **State** | open |
| **Labels** | `Performance`, `assumptions`, `core.evalf` |
| **Opened** | 2025-05-24 |
| **Updated** | 2025-05-25 |

## Body

Consider the following case:

``` Python
import sympy as sp

a = sp.Symbol("a", real=True)
b = sp.Symbol("b", real=True, nonnegative=True)
c = b * sp.sqrt(2 / sp.pi) * sp.exp(-(a / b) ** 2 / 2) + a * sp.erf((a / b) / sp.sqrt(2))
d = sp.real_root(a ** 2 + b ** 2 - c ** 2, 2)

def f(a_value, b_value):
    d_sub = d.subs({a: a_value, b: b_value})       # Hangs here rendomly
    return float(d_sub)

if __name__ == "__main__":
    print(f(1.0, 0.005))
```

The code works. But when executing the specific case `f(1.0, 0.005)` multiple times, it randomly produces the result, or enters an infinite loop in function `mpf_erf()` during the execution of `d.subs()`:

``` Python
def mpf_erf(x, prec, rnd=round_fast):
    [...]
    while term:
        t = ((t * t2) >> wp) // k
        term = t // (2*k+1)
        if k & 1:
            s -= term
        else:
            s += term
        k += 1
    [...]
```

Tested with:
Scipy 1.14.0
Python 3.11.10, 3.12.3

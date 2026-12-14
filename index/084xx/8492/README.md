# 8492: Falling factorial can be extended to non-integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8492](https://github.com/sympy/sympy/issues/8492) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2014-11-21 |
| **Updated** | 2020-12-21 |

## Body

According to Wikipedia:

> The rising factorial can be extended to [[real number|real]] values of _n_ using the Gamma function provided _x_ and _x + n_ are complex numbers that are not negative integers:
> 
> ```
> x^{(n)}=\frac{\Gamma(x+n)}{\Gamma(x)}
> ```
> 
> and so can the falling factorial:
> 
> ```
> (x)_n=\frac{\Gamma(x+1)}{\Gamma(x-n+1)}.
> ```

According to our docstring of `ff`:

> It is defined by
> 
> ```
> ff(x, k) = x * (x-1) * ... * (x - k+1)
> ```
> 
> where 'x' can be arbitrary expression and 'k' is an integer.

(a similar docstring describes the `RisingFactorial`).

Do you think we should extend these functions as well? At the moment, it seems like `ff(x, k)` is not evaluated if `k` is not an integer.


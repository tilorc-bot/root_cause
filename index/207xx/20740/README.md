# 20740: Integrals of x**n * log(x)**-m

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20740](https://github.com/sympy/sympy/issues/20740) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-01-05 |
| **Updated** | 2022-06-12 |

## Body

```python3
>>> Integral(x**n * log(x)**-1, x).doit()
Ei((n + 1)*log(x))
>>> Integral(x**n * log(x)**-2, x).doit()
Integral(x**n/log(x)**2, x)
>>> Integral(x**n * log(x)**-3, x).doit()
Integral(x**n/log(x)**3, x)
```
SymPy is not able to compute the integrals in the form of `x**n * log(x)**-m` even though there is a reduction formula
![Screen Shot 2021-01-05 at 16 24 41](https://user-images.githubusercontent.com/34944973/103618003-8c153c00-4f72-11eb-9e18-f7c46159b3ac.png)

It can also make sense to change the first result to give piecewise result since `Ei((n + 1)*log(x))` is wrong for `n = -1` and it should have an elementary integral.

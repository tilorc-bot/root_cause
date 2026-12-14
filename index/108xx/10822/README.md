# 10822: simplify expressions containing cmplx nums and im()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10822](https://github.com/sympy/sympy/issues/10822) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-03-14 |
| **Updated** | 2019-03-19 |

## Body

``` py
k = symbols('k')
simplify(exp(I*(k-k.conjugate())) - 
         exp(-2*im(k))))

# returns (instead of 0)
exp(I*k)*exp(-I*conjugate(k)) - exp(-2*im(k))
```

also see #5395 and its fix in #1923

If the expression gets expanded (`complex=True`) then `simplify` returns the desired result. Is it really intended to manually expand the above expression in order to simplify it to 0?


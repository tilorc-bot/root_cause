# 21528: Simplify does not terminate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21528](https://github.com/sympy/sympy/issues/21528) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `simplify` |
| **Opened** | 2021-05-27 |
| **Updated** | 2021-05-27 |

## Body

Problematic expression: `Eq(-sqrt(x + 10) + sqrt(x - 2), 2*sqrt(x + 7))`

## Tested on:

- 1.8 (used in the following case), 
- 1.6.2 
- 1.5.1 at https://live.sympy.org/ (eventually returning a `Error: Operation timed out.`)


## Reproduce:

```sh
root@baa5b28bf15c:/# python3
Python 3.6.9 (default, Jan 26 2021, 15:33:00)
[GCC 8.4.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy
>>> sympy.simplify("Eq(-sqrt(x + 10) + sqrt(x - 2), 2*sqrt(x + 7))", ratio=1.0)
``` 

## Traceback:

```
^CTraceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.6/dist-packages/sympy/simplify/simplify.py", line 592, in simplify
    return _eval_simplify(**kwargs)
  File "/usr/local/lib/python3.6/dist-packages/sympy/core/relational.py", line 566, in _eval_simplify
    e = super()._eval_simplify(**kwargs)
  File "/usr/local/lib/python3.6/dist-packages/sympy/core/relational.py", line 317, in _eval_simplify
    elif dif.equals(0):  # XXX this is expensive
  File "/usr/local/lib/python3.6/dist-packages/sympy/core/expr.py", line 751, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)
  File "/usr/local/lib/python3.6/dist-packages/sympy/core/expr.py", line 674, in is_constant
    if b is not None and b is not S.NaN and b.equals(a) is False:
  File "/usr/local/lib/python3.6/dist-packages/sympy/core/expr.py", line 828, in equals
    mp = minimal_polynomial(diff)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/numberfields.py", line 672, in minimal_polynomial
    result = _minpoly_compose(ex, x, domain)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/numberfields.py", line 551, in _minpoly_compose
    res = _minpoly_add(x, dom, *ex.args)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/numberfields.py", line 366, in _minpoly_add
    mp = _minpoly_op_algebraic_element(Add, p, px, x, dom, mp1=mp)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/numberfields.py", line 279, in _minpoly_op_algebraic_element
    _, factors = r.factor_list()
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/polytools.py", line 3336, in factor_list
    coeff, factors = f.rep.factor_list()
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/polyclasses.py", line 795, in factor_list
    coeff, factors = dmp_factor_list(f.rep, f.lev, f.dom)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/factortools.py", line 1381, in dmp_factor_list
    return dup_factor_list(f, K0)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/factortools.py", line 1330, in dup_factor_list
    coeff, factors = dup_zz_factor(f, K)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/factortools.py", line 676, in dup_zz_factor
    H = dup_zz_zassenhaus(g, K)
  File "/usr/local/lib/python3.6/dist-packages/sympy/polys/factortools.py", line 369, in dup_zz_zassenhaus
    q = q*g[i][-1]
KeyboardInterrupt
```

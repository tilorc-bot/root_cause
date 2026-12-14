# 7142: simplify giving an error: "AttributeError: 'And' object has no attribute 'as_numer_denom'"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7142](https://github.com/sympy/sympy/issues/7142) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2013-10-04 |
| **Updated** | 2019-04-16 |

## Body

I've been extensively using SymPy in our structural modelling activities and this was the first time I see such error:
```
Traceback (most recent call last):
  File "k1_ijk.py", line 10, in <module>
    v = sympy.simplify(v)
  File "C:\clones\sympy\sympy\simplify\simplify.py", line 3676, in simplify
    _e = cancel(expr)
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6060, in cancel
    nc = [cancel(i) for i in nc]
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6060, in cancel
    nc = [cancel(i) for i in nc]
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6060, in cancel
    nc = [cancel(i) for i in nc]
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6060, in cancel
    nc = [cancel(i) for i in nc]
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6060, in cancel
    nc = [cancel(i) for i in nc]
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6070, in cancel
    reps.append((e, cancel(e)))
  File "C:\clones\sympy\sympy\polys\polytools.py", line 6037, in cancel
    p, q = f.as_numer_denom()
AttributeError: 'And' object has no attribute 'as_numer_denom'
```

I've added a Gist containing only the necessary to reproduce this error. https://gist.github.com/saullocastro/6812663

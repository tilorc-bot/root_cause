# 4578: limit(log(1/a-x),x,oo) == oo? (was: cannot compute leadterm; series.leadterm)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4578](https://github.com/sympy/sympy/issues/4578) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2009-06-18 |
| **Updated** | 2021-11-19 |

## Body

Original issue for #4578: http://code.google.com/p/sympy/issues/detail?id=1479
Original author: https://code.google.com/u/117933771799683895267/

This is perhaps related to issue #4312 but here is a very simple expression
that exhibits the problem:

```
>>> a,x
(a, x)
>>> limit(log(a-x),x,oo) #no problem here
oo
>>> limit((1/a-x),x,oo) #no problem here
-oo + 1/a
>>> limit(log(1/a-x),x,oo) #but this fails
Traceback (most recent call last):
  File "<interactive input>", line 1, in <module>
  File "sympy\series\limits.py", line 77, in limit
    r = gruntz(e, z, z0, dir)
  File "sympy\sympy\series\gruntz.py", line 487, in gruntz
    return limitinf(e, z)
  File "sympy\series\gruntz.py", line 333, in limitinf
    c0, e0 = mrv_leadterm(e,x)
  File "sympy\series\gruntz.py", line 391, in mrv_leadterm
    mrv_leadterm_up = mrv_leadterm(e_up, x, Omega_up)
  File "sympy\series\gruntz.py", line 402, in mrv_leadterm
    return series.leadterm(wsym)
  File "sympy\core\basic.py", line 2212, in leadterm
    raise ValueError("cannot compute leadterm(%s, %s), got c=%s" % (self,
x, c))
ValueError: cannot compute leadterm(-log(a) - _w/a + log(-a/_w), _w), got
c=-log(_w)
```


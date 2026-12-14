# 8108: Substitution returns invalid output before simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8108](https://github.com/sympy/sympy/issues/8108) |
| **State** | open |
| **Labels** | `calculus`, `functions.elementary.piecewise` |
| **Opened** | 2014-09-26 |
| **Updated** | 2019-03-24 |

## Body

I tried the following function:

``` python
x = Symbol('x', real=True)
f = abs(x) ** E
g = f.diff()
```

Then `g`, before simplification, looks like that:

``` python
E*Abs(x)**E*sign(x)/Abs(x)
```

However, that representation yields a wrong result when 0 is substituted instead of `x`:

``` python
In [113]: g.subs({x: 0})
Out[113]: nan
```

Simplification solves this:

``` python
In [115]: simplify(g).subs({x: 0})
Out[115]: 0
```


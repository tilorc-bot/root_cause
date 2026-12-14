# 14810: replace yields wrong result for Subs if encountered in Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14810](https://github.com/sympy/sympy/issues/14810) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-06-19 |
| **Updated** | 2019-02-09 |

## Body

First of all, sorry for the cumbersome title; Consider the following rather dumb case:
```
import sympy as sp
a, b, c = sp.symbols("a b c")
expr = sp.Subs(a, a, b)
```
As one would expect, `expr.replace(a, c)` correctly yields `Subs(c, (c,), (b,))` . However, if the object of interest is an `Add` instance as in
```
expr2 = sp.Subs(a, a, b) + 1
```
a call to `expr2.replace(a, c)` yields `Subs(c, (_Dummy_19,), (b,)) + 1` .

**Traceback**
As it occurs  to me, the work here is mostly done in `Basic._xreplace` which correctly substitutes the dummy symbols and rebuilds the `Subs`expression. However, once it is time to rebuild the `Add` term, the call to `self.func(*args)` (line 1125 in basic.py) somehow returns self.

Tracing the issue into the cache, somewhere `Subs.__eq__(self, other)` is called, whereby
```
self = Subs(_Dummy_18, (_Dummy_19,), (b,))
other = Subs(_Dummy_18, (c,), (b,)) .
```
Since only the `_expr` attributes are compared, they are decided to be equal and thus, the original, non-substituted object is returned.

**Solution**
One obvious solution would be to extend the equality check of `Subs` to all parameters, if this is going in the right direction I would be happy to submit a PR for this issue.

# 19929: `replace()` over agressive with functions, but not symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19929](https://github.com/sympy/sympy/issues/19929) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-08-09 |
| **Updated** | 2020-08-09 |

## Body

When trying to put a pair of ratios under a common denominator, my `replace()` also transformed the sum `f(t) + g(t)`, by first multiplying top and bottom by the denominator, then combining:
 
```
  >>> x = Function('x')(t)
  >>> f = Function('f')(t)
  >>> g = Function('g')(t)
  >>> a,b = Wild('a'), Wild('b')
  >>> f + g

  f(t) + g(t)

  >>> (f + g).replace(a/x + b/x, (a + b)/x)

  f(t)⋅x(t) + g(t)⋅x(t)
  ─────────────────────
           x(t)
```

Oddly, this doesn't happen when we use symbols for either `f` & `g`, or `x`, or both:
```
  >>> var('x f g')
  >>> (f + g).replace(a/x + b/x, (a + b)/x)
  f + g
```

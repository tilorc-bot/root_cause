# 4689: Reduce powers of sin's and cos's to multi-argument functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4689](https://github.com/sympy/sympy/issues/4689) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `simplify` |
| **Opened** | 2009-08-10 |
| **Updated** | 2021-11-19 |

## Body

```
I don't know what the name of such a function would be, but we need a way to apply the identities:
sin(x)**2 => 1/2 - cos(2*x)/2
cos(x)**2 => 1/2 + cos(2*x)/2

There are also rules for combination of sins and cos, and higher powers.  See http://en.wikipedia.org/wiki/Trig_identities#Power-reduction_formulas .

Probably we should also have a way to go the other way too.
```

Original issue for #4689: http://code.google.com/p/sympy/issues/detail?id=1590
Original author: https://code.google.com/u/asmeurer@gmail.com/


# 12790: simplify ratio of powers with exponents that are opposite in sign

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12790](https://github.com/sympy/sympy/issues/12790) |
| **State** | open |
| **Labels** | `Could Close`, `simplify` |
| **Opened** | 2017-06-23 |
| **Updated** | 2021-11-18 |

## Body

Although a Symbol exponent behaves as expected,
```
>>> k**m/k**m
1
```
a more complicated exponent causes problems that are resolved by a call to simplify
```
>>> k**(m-2)/(k**(m-2))
k**(-m + 2)*k**(m - 2)
>>> simplify(_)
1
```
Is this case trivial enough to expect that it should simplify to 1 automatically?

# 7196: A relatively straightforward integral like sqrt(x/(a-x)) (0 < x <=a ) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7196](https://github.com/sympy/sympy/issues/7196) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-11-07 |
| **Updated** | 2019-04-15 |

## Body

```
a,x=Symbol('a x')
integrate(sqrt(x/(a-x)),x)
```
Result:
```
Integral(sqrt(x/(a-x))
```
Wolfram alpha is able to do this (GIF of result attached).

BTW, this integral appears when calculating the time for a particle to drop from a distance a to center-of-force under inverse-square attraction.

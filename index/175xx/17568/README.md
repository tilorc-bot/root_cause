# 17568: Error in ImageSet intersection (diophantine TypeError)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17568](https://github.com/sympy/sympy/issues/17568) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-09-02 |
| **Updated** | 2019-12-24 |

## Body

```
s1 = solveset(cos(x),x)
s2=solveset(sin(x)+Integer(7)/30,x)
s1.intersect(s2)
```

```
TypeError: 
Equation should be a polynomial with Rational coefficients.
```

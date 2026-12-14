# 19679: exp is not moved under the ImageSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19679](https://github.com/sympy/sympy/issues/19679) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-07-01 |
| **Updated** | 2020-07-03 |

## Body

Is it possible to rewrite 
```
exp(ImageSet(Lambda(_n, 2*_n*I*pi), Complement(Integers, FiniteSet(0))))
```
as
```
ImageSet(Lambda(_n, exp(2*_n*I*pi)), Complement(Integers, FiniteSet(0)))
```
In general how to make `f(ImageSet(Lambda(n, g(n))))` `ImageSet(Lambda(n, f(g(n))))` automatically?

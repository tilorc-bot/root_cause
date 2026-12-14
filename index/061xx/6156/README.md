# 6156: Closed form results for meijerg functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6156](https://github.com/sympy/sympy/issues/6156) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-02-12 |
| **Updated** | 2021-11-19 |

## Body

```
We should do more closed form results for meijerg functions. When computing

cosine_transform(1/(a+t), t, w)

the result contains

meijerg(((1/2, 0), ()), ((1/2, 0, 0), (1/2,)), a**2*w**2/4)

which can be simplified further. In a similar example:

cosine_transform(1/sqrt(a**2+t**2), t, w)

we get:

meijerg(((1/2,), ()), ((0, 0), (1/2,)), a**2*w**2/4)

More similar examples can be found in the sine/cosine/Fourier transform notebooks.
```

Original issue for #6156: http://code.google.com/p/sympy/issues/detail?id=3057
Original author: https://code.google.com/u/107490137238222069432/


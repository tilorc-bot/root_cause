# 6155: Closed-form results of sums of meijerg functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6155](https://github.com/sympy/sympy/issues/6155) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-02-12 |
| **Updated** | 2021-11-19 |

## Body

```
Sometimes the sum of two or more meijerg functions should simplify.
The functions usually differ only in the argument. Simplification
does not happen as long as we do/can not combine the functions.

The following examples come from various integral transforms:

fourier_transform(1/(2*a)*exp(-a*Abs(t)), t, w)

The sum should simplify:
meijerg(((1/2,), ()), ((1/2, 0, 1/2), ()), a**2*t**2*exp_polar(-I*pi)/4) + meijerg(((1/2,), ()), ((1/2, 0, 1/2), ()), a**2*t**2*exp_polar(I*pi)/4)

Another one:

fourier_transform(1/(t**2+a**2), t, w)

where

meijerg(((1/2,), ()), ((1/2, 0, 1/2), ()), pi**2*a**2*w**2*exp_polar(-I*pi)) + meijerg(((1/2,), ()), ((1/2, 0, 1/2), ()), pi**2*a**2*w**2*exp_polar(I*pi))

should simplify. (Each of those transformations has a very simple closed form result.)

There are even more examples of the very same kind in the sine/cosine/Fourier transform notebooks.
```

Original issue for #6155: http://code.google.com/p/sympy/issues/detail?id=3056
Original author: https://code.google.com/u/107490137238222069432/
Referenced issues: #5812


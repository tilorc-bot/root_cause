# 30183: Missing elements in FiniteFourierSeries after shift, shiftx and scalex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30183](https://github.com/sympy/sympy/issues/30183) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-31 |
| **Updated** | 2026-08-04 |

## Body

Tested on Python 3.14.6 and sympy 1.14.0 and the master branch.

When using scale, scalex and shiftx on a FiniteFourierSeries, the an and bn dictionaries have missing elements. Minimal example:
```
import sympy as s

t = s.Symbol('t',real=True)
x = sum([s.cos(m*t) for m in range(5)])
fx = s.fourier_series(x,(t,0,2*s.pi))

print(f'Original: {fx.an}')
print(f'Scaled: {fx.scale(1).an}')
print(f'Shifted: {fx.shift(0).an}')
print(f'Scaled in x: {fx.scalex(1).an}')
print(f'Shifted in x: {fx.shiftx(0).an}')
```
Output is expected to be the same in all cases, but this is only true for `shift`:
```
Original: {1: 1, 2: 1, 3: 1, 4: 1}
Scaled: {1: 1, 2: 1}
Shifted: {1: 1, 2: 1, 3: 1, 4: 1}
Scaled in x: {1: 1, 2: 1}
Shifted in x: {1: 1, 2: 1}
```
I think this is because the code for scale, scalex and shiftx all contain `self.truncate()`:

https://github.com/sympy/sympy/blob/16fa855354eb7bcabd3fe10993841e03b1382692/sympy/series/fourier.py#L571-L581

As I can tell, truncate() is inherited from FourierSeries where it has a default value of 3, leading to the missing terms. 

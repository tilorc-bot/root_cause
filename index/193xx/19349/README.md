# 19349: solve with re and im parts is missing simplifying condition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19349](https://github.com/sympy/sympy/issues/19349) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-05-17 |
| **Updated** | 2020-05-18 |

## Body

Noticed [here](https://stackoverflow.com/questions/61833932/using-sympy-to-solve-complex-systems-containing-abs-operation/61836319), the following equations, written in terms of re and im parts, could try to re-write variables not appearing with re/im in terms of re/im.
```
_abs = Abs # save definition

Abs = lambda x: sqrt(re(x)**2 + im(x)**2)
I1, I2, I3, Z3 = symbols("I1, I2, I3, Z3", real=False)
R2 = symbols("R2", real = True)
f1 = I2 * R2 - 220
f2 = I3 * Z3 - 220
f3 = Abs(I1) - 4
f4 = Abs(I2) - 2
f5 = Abs(I3) - 3

eq=solve([f1, f2, f3, f4, f5], [I1, I2, I3, R2, Z3])

Abs = _abs # restore definition
```
gives
```
[{
    re(I1): (I1**2 + 16)/(2*I1), 
    im(I1): I*(16 - I1**2)/(2*I1), 
    re(I2): (R2**2 + 12100)/(110*R2), 
    im(I2): I*(R2**2 - 12100)/(110*R2), 
    re(I3): (9*Z3**2 + 48400)/(440*Z3), 
    im(I3): I*(9*Z3**2 - 48400)/(440*Z3), 
    I2: 220/R2, 
    I3: 220/Z3}]
```
But if `I2` were written as `re(I2) + I*im(I2)` then equation `f1` would allow it to conclude that `im(I2)` = 0 so `R2 = 110` and `I2 = 2`.

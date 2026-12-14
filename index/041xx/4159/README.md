# 4159: integrate(sqrt(25-x)*sqrt(1+1/(4*(25-x))),x) can't do it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4159](https://github.com/sympy/sympy/issues/4159) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2008-08-29 |
| **Updated** | 2021-04-24 |

## Body

```python
In [2]: integrate(sqrt(25-x)*sqrt(1+1/(4*(25-x))),x)
Out[2]: 
⌠  
⎮     ⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽  
⎮    ╱         1        ⎽⎽⎽⎽⎽⎽⎽⎽  
⎮   ╱  1 + ───────── ⋅╲╱ 25 - x  dx
⎮ ╲╱       100 - 4⋅x  
⌡                                  
```
Sage:
```python
sage: integral(sqrt(25-x)*sqrt(1+1/(4*(25-x))),x)
sqrt(4_x - 101)_(4_I_x - 101*I)/12
```

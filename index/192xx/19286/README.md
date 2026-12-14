# 19286: Integral doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19286](https://github.com/sympy/sympy/issues/19286) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-05-10 |
| **Updated** | 2020-05-15 |

## Body

Hi, this doesn't work :  
```
integrate(sqrt(1+(0.5*(exp(0.03*x)-exp(-0.03*x)))**2),(x,-100,100))
```
The software wxMaxima finds the answer.

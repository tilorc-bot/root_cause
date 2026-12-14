# 25197: Simple exponential integral error in an otherwise case

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25197](https://github.com/sympy/sympy/issues/25197) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2023-05-31 |
| **Updated** | 2023-06-03 |

## Body

SymPy calculates wrong result for exponential integral of exp( (b-a)\*tau - b\*t ), in case when b=a. Expected result is t\*exp(-b\*t) while returned result is t. Result in case a!=b is correct. 

```python
from sympy import * 
tau, t = symbols(r"\tau t", real=True, positive=True)
a, b = symbols(r"a b", real=True, positive=True)
( exp( (b-a)*tau - b*t  ) ).integrate((tau, 0, t)).simplify()
```


However, correct result can be obtained by replacing last line with 
```python
( exp( (b-a)*tau - b*t  ) ).expand().integrate((tau, 0, t)).simplify()
```
or by manually expanding the exponential expression. 


